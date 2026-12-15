// Community domains show their own community; every other domain goes to the main domain, keeping the path.
const MAIN = 'manuelraragon.com';
const COMMUNITY = {
  'thetaxperspective.com': 'the-tax-perspective',
  'yourpastisalesson.com': 'your-past-is-a-lesson',
};
export async function onRequest({ request, next, env }) {
  const u = new URL(request.url);
  let host = u.hostname;

  // www.<community>.com -> <community>.com
  if (host.startsWith('www.') && COMMUNITY[host.slice(4)]) {
    u.hostname = host.slice(4); u.protocol = 'https:'; u.port = '';
    return Response.redirect(u.toString(), 301);
  }

  const slug = COMMUNITY[host];
  if (slug) {
    const p = u.pathname;
    const cm = '/community/' + slug + '/';
    const serve = path => env.ASSETS.fetch(new Request(new URL(path, u), request));
    // The Tax Perspective: state guides at /states, plus this domain's own sitemap and robots
    if (slug === 'the-tax-perspective') {
      if (p === '/sitemap.xml' || p === '/robots.txt') return serve('/ttp-states' + p);
      if (p === '/states' || p === '/states/' || p === '/states/index.html') {
        if (p !== '/states') return Response.redirect('https://' + host + '/states', 301);
        return serve('/ttp-states/');
      }
      const sm = p.match(/^\/states\/([a-z-]+)(\/(?:income-tax|sales-property-tax|deadlines|about))?(\/|\/index\.html)?$/);
      if (sm) {
        const base = '/states/' + sm[1] + (sm[2] || '');
        if (sm[3]) return Response.redirect('https://' + host + base, 301);
        return serve('/ttp-states/' + sm[1] + (sm[2] || '') + '/');
      }
      if (p === '/free-book' || p === '/free-book/' || p === '/free-book/index.html') {
        if (p !== '/free-book') return Response.redirect('https://' + host + '/free-book' + u.search, 301);
        return serve('/ttp-free-book/');
      }
      if (p.startsWith('/ttp-states')) {
        const rest = p.slice('/ttp-states'.length).replace(/\/(index\.html)?$/, '');
        return Response.redirect('https://' + host + '/states' + rest, 301);
      }
    }
    // Book landing page at the root of the book's own domain
    if (p === '/' || p === '/index.html') return serve('/site/' + slug + '/');
    // The book's reader community at /community
    if (p === '/community' || p === '/community/') return serve(cm);
    // Long addresses -> clean ones
    if (p === cm || p === cm + 'index.html' || p === '/community/' + slug) return Response.redirect('https://' + host + '/community', 301);
    if (p.startsWith('/site/' + slug)) return Response.redirect('https://' + host + '/', 301);
    // Files the pages need (scripts, styles, images, fonts) load normally
    const last = p.split('/').pop();
    if (last.includes('.') || p.startsWith('/api/')) return next();
    // Any other page belongs to the main site
    u.hostname = MAIN; u.protocol = 'https:'; u.port = '';
    return Response.redirect(u.toString(), 301);
  }

  // On the main site, a book's community and landing page now live on the book's own domain
  if (host === MAIN) {
    if (u.pathname.startsWith('/ttp-states')) {
      const rest = u.pathname.slice('/ttp-states'.length).replace(/\/(index\.html)?$/, '');
      if (!rest.includes('.')) return Response.redirect('https://thetaxperspective.com/states' + rest, 301);
    }
    for (const [dom, sl] of Object.entries(COMMUNITY)) {
      if (u.pathname.startsWith('/community/' + sl)) return Response.redirect('https://' + dom + '/community', 301);
      if (u.pathname.startsWith('/site/' + sl)) return Response.redirect('https://' + dom + '/', 301);
    }
  }

  if (host !== MAIN && !host.endsWith('.pages.dev') && host !== 'localhost') {
    u.protocol = 'https:'; u.hostname = MAIN; u.port = '';
    return Response.redirect(u.toString(), 301);
  }
  return next();
}
