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
    const home = '/community/' + slug + '/';
    // Home of the community domain shows the community page
    if (p === '/' || p === '/index.html') {
      return env.ASSETS.fetch(new Request(new URL(home, u), request));
    }
    // Old long address on this domain -> clean home
    if (p === home || p === home + 'index.html' || p === '/community/' + slug) {
      return Response.redirect('https://' + host + '/', 301);
    }
    // Files the page needs (scripts, styles, images, fonts) load normally
    const last = p.split('/').pop();
    if (last.includes('.') || p.startsWith('/api/')) return next();
    // Any other page belongs to the main site
    u.hostname = MAIN; u.protocol = 'https:'; u.port = '';
    return Response.redirect(u.toString(), 301);
  }

  if (host !== MAIN && !host.endsWith('.pages.dev') && host !== 'localhost') {
    u.protocol = 'https:'; u.hostname = MAIN; u.port = '';
    return Response.redirect(u.toString(), 301);
  }
  return next();
}
