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
