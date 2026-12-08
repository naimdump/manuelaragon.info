// Send every other domain (manuelaragon.info, www) to the main domain, keeping the path.
export async function onRequest({ request, next }) {
  const u = new URL(request.url);
  if (u.hostname !== 'manuelraragon.com' && !u.hostname.endsWith('.pages.dev') && u.hostname !== 'localhost') {
    u.protocol = 'https:'; u.hostname = 'manuelraragon.com'; u.port = '';
    return Response.redirect(u.toString(), 301);
  }
  return next();
}
