// Visit counter (Vercel Web Analytics). Only runs on the Vercel site: the script it
// loads is served by Vercel itself and does not exist on GitHub Pages or locally.
(function () {
    if (location.hostname !== 'san-antero-condo.vercel.app') return;
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    var s = document.createElement('script');
    s.defer = true;
    s.src = '/_vercel/insights/script.js';
    document.head.appendChild(s);

    // WhatsApp taps are recorded as a view of a made-up path (/clic-whatsapp/<button>),
    // because custom events need a paid plan. The links themselves stay untouched.
    // Exclude these paths when counting real page views.
    window.contarWhatsApp = function (place) {
        var lang = document.documentElement.lang === 'en' ? '/en' : '';
        try { window.va('pageview', { path: lang + '/clic-whatsapp/' + place }); } catch (e) { /* never block the link */ }
    };
    document.addEventListener('click', function (e) {
        var a = e.target.closest && e.target.closest('a[href*="wa.me"]');
        if (a) window.contarWhatsApp(a.dataset.ctaLocation || 'otro');
    }, true);
})();
