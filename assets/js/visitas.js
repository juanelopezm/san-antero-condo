// Visit counter (Vercel Web Analytics). Only runs on the Vercel site: the script it
// loads is served by Vercel itself and does not exist on GitHub Pages or locally.
(function () {
    if (location.hostname !== 'san-antero-condo.vercel.app') return;
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    var s = document.createElement('script');
    s.defer = true;
    s.src = '/_vercel/insights/script.js';
    document.head.appendChild(s);
})();
