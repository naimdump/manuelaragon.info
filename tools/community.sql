-- Manuel R. Aragon · Reader communities (manuelraragon.com/community)
-- Run once in Supabase → SQL Editor. Safe to run again.

create table if not exists cm_profiles (
  id uuid primary key references auth.users on delete cascade,
  name text not null check (char_length(name) between 1 and 60),
  created_at timestamptz not null default now()
);
create table if not exists cm_admins (user_id uuid primary key references auth.users on delete cascade);
create table if not exists cm_members (
  user_id uuid not null references cm_profiles(id) on delete cascade,
  community text not null check (community in ('the-tax-perspective','your-past-is-a-lesson')),
  joined_at timestamptz not null default now(),
  primary key (user_id, community)
);
create table if not exists cm_posts (
  id bigint generated always as identity primary key,
  community text not null check (community in ('the-tax-perspective','your-past-is-a-lesson')),
  author uuid not null default auth.uid() references cm_profiles(id) on delete cascade,
  kind text not null default 'post' check (kind in ('post','question','tip','update')),
  body text not null check (char_length(body) between 1 and 4000),
  pinned boolean not null default false,
  answered boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists cm_posts_c on cm_posts (community, created_at desc);
create table if not exists cm_comments (
  id bigint generated always as identity primary key,
  post_id bigint not null references cm_posts(id) on delete cascade,
  author uuid not null default auth.uid() references cm_profiles(id) on delete cascade,
  body text not null check (char_length(body) between 1 and 2000),
  created_at timestamptz not null default now()
);
create index if not exists cm_comments_p on cm_comments (post_id, created_at);
create table if not exists cm_likes (
  post_id bigint not null references cm_posts(id) on delete cascade,
  user_id uuid not null default auth.uid() references cm_profiles(id) on delete cascade,
  primary key (post_id, user_id)
);

create or replace function cm_is_admin() returns boolean language sql stable security definer set search_path = public as
$$ select exists (select 1 from cm_admins where user_id = auth.uid()) $$;
create or replace function cm_is_member(c text) returns boolean language sql stable security definer set search_path = public as
$$ select cm_is_admin() or exists (select 1 from cm_members where user_id = auth.uid() and community = c) $$;
create or replace function cm_post_community(p bigint) returns text language sql stable security definer set search_path = public as
$$ select community from cm_posts where id = p $$;
create or replace function cm_member_counts() returns table (community text, members bigint) language sql stable security definer set search_path = public as
$$ select community, count(*) from cm_members group by community $$;
grant execute on function cm_member_counts() to anon, authenticated;

-- A question is marked answered when Manuel comments on it.
create or replace function cm_mark_answered() returns trigger language plpgsql security definer set search_path = public as
$$ begin
  if exists (select 1 from cm_admins where user_id = new.author) then
    update cm_posts set answered = true where id = new.post_id and kind = 'question';
  end if; return new; end $$;
drop trigger if exists cm_answered on cm_comments;
create trigger cm_answered after insert on cm_comments for each row execute function cm_mark_answered();

alter table cm_profiles enable row level security;
alter table cm_admins enable row level security;
alter table cm_members enable row level security;
alter table cm_posts enable row level security;
alter table cm_comments enable row level security;
alter table cm_likes enable row level security;

drop policy if exists p_sel on cm_profiles; create policy p_sel on cm_profiles for select to authenticated using (true);
drop policy if exists p_ins on cm_profiles; create policy p_ins on cm_profiles for insert to authenticated with check (id = auth.uid());
drop policy if exists p_upd on cm_profiles; create policy p_upd on cm_profiles for update to authenticated using (id = auth.uid()) with check (id = auth.uid());

drop policy if exists a_sel on cm_admins; create policy a_sel on cm_admins for select to authenticated using (true);

drop policy if exists m_sel on cm_members; create policy m_sel on cm_members for select to authenticated using (user_id = auth.uid() or cm_is_member(community));
drop policy if exists m_ins on cm_members; create policy m_ins on cm_members for insert to authenticated with check (user_id = auth.uid());
drop policy if exists m_del on cm_members; create policy m_del on cm_members for delete to authenticated using (user_id = auth.uid());

drop policy if exists po_sel on cm_posts; create policy po_sel on cm_posts for select to authenticated using (cm_is_member(community));
drop policy if exists po_ins on cm_posts; create policy po_ins on cm_posts for insert to authenticated with check (
  author = auth.uid() and cm_is_member(community) and answered = false
  and ((kind in ('post','question') and pinned = false) or cm_is_admin()));
drop policy if exists po_upd on cm_posts; create policy po_upd on cm_posts for update to authenticated using (cm_is_admin()) with check (cm_is_admin());
drop policy if exists po_del on cm_posts; create policy po_del on cm_posts for delete to authenticated using (author = auth.uid() or cm_is_admin());

drop policy if exists c_sel on cm_comments; create policy c_sel on cm_comments for select to authenticated using (cm_is_member(cm_post_community(post_id)));
drop policy if exists c_ins on cm_comments; create policy c_ins on cm_comments for insert to authenticated with check (author = auth.uid() and cm_is_member(cm_post_community(post_id)));
drop policy if exists c_del on cm_comments; create policy c_del on cm_comments for delete to authenticated using (author = auth.uid() or cm_is_admin());

drop policy if exists l_sel on cm_likes; create policy l_sel on cm_likes for select to authenticated using (cm_is_member(cm_post_community(post_id)));
drop policy if exists l_ins on cm_likes; create policy l_ins on cm_likes for insert to authenticated with check (user_id = auth.uid() and cm_is_member(cm_post_community(post_id)));
drop policy if exists l_del on cm_likes; create policy l_del on cm_likes for delete to authenticated using (user_id = auth.uid());

-- Public preview: anyone can read Manuel's tips and updates (member posts stay private).
create or replace function cm_is_admin_user(u uuid) returns boolean language sql stable security definer set search_path = public as
$$ select exists (select 1 from cm_admins where user_id = u) $$;
grant execute on function cm_is_admin_user(uuid) to anon, authenticated;
drop policy if exists po_pub on cm_posts; create policy po_pub on cm_posts for select to anon, authenticated using (kind in ('tip','update') and cm_is_admin_user(author));
drop policy if exists p_pub on cm_profiles; create policy p_pub on cm_profiles for select to anon using (cm_is_admin_user(id));

-- After Manuel signs in once on the site, make him the admin (replace the email):
-- insert into cm_profiles (id, name) select id, 'Manuel R. Aragon' from auth.users where email = 'MANUEL_EMAIL' on conflict (id) do update set name = excluded.name;
-- insert into cm_admins (user_id) select id from auth.users where email = 'MANUEL_EMAIL' on conflict do nothing;
