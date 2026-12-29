// Shared site enhancements: hero carousel, availability form handler, WhatsApp deep links,
// analytics event tracking (structured data / JSON-LD lives statically in each
// page's <head> — see PRD-003)

(function() {
    // Captured synchronously so it's still valid inside async callbacks below (PRD-004).
    var THIS_SCRIPT_URL = document.currentScript && document.currentScript.src;

    // Canonical booking number (PRD-004): the site previously split traffic across
    // two numbers; +573015382699 was already used by 18 of 20 wa.me links.
    var BOOKING_PHONE = '+573015382699';

    // Studios sleep 5 or 6 depending on the unit; allow 6 for all until the owner says which is which.
    var UNIT_CAPACITY = { '101': 6, '102': 6, '103': 6, '104': 6, '201': 10, '202': 10 };
    var MAX_GUESTS_ANY_UNIT = 10;

    var pricingByUnit = null; // populated by loadPricing() if assets/data/pricing.json has usable numbers

    // PRD-007: inert until the owner creates a GA4 property and this is filled in
    // (format "G-XXXXXXXXXX") — with it empty, nothing loads and no events fire
    // anywhere, so this is always safe to leave as-is. See docs/prds/PRD-007.
    var GA_MEASUREMENT_ID = '';

    function initAnalytics() {
        if (!GA_MEASUREMENT_ID) return;
        window.dataLayer = window.dataLayer || [];
        window.gtag = function () { window.dataLayer.push(arguments); };
        window.gtag('js', new Date());
        window.gtag('config', GA_MEASUREMENT_ID);
        var s = document.createElement('script');
        s.async = true;
        s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_MEASUREMENT_ID;
        document.head.appendChild(s);
    }

    // Works whether or not GA4 is configured yet — pushes to dataLayer if gtag.js
    // is loaded, otherwise just logs, so instrumentation can land now and start
    // producing real data the moment GA_MEASUREMENT_ID is filled in.
    function trackEvent(name, params) {
        if (window.dataLayer) {
            window.dataLayer.push(Object.assign({ event: name }, params || {}));
        } else {
            try { console.log('Event:', name, params || {}); } catch (e) { /* noop */ }
        }
    }

    // PRD-002: hero slides 2+ carry their background image in data-bg instead of
    // an inline style, so only the first (already-visible, preloaded) slide's
    // image downloads on page load. This applies the real background just before
    // a slide can be seen — on init (for the starting neighbors) and on every
    // transition — instead of every slide's photo loading eagerly.
    function applyLazyHeroBackgrounds(swiper) {
        const indices = [swiper.activeIndex - 1, swiper.activeIndex, swiper.activeIndex + 1];
        indices.forEach((i) => {
            const el = swiper.slides[i];
            if (el && el.dataset && el.dataset.bg && !el.style.backgroundImage) {
                el.style.backgroundImage = `url('${el.dataset.bg}')`;
            }
        });
    }

    function initHeroCarousel() {
        if (typeof Swiper === 'undefined' || !document.querySelector('.swiper-container')) return;
        // PRD-006: an auto-advancing carousel is exactly what prefers-reduced-motion
        // asks sites to stop doing. Controls (prev/next/pagination) still work either way.
        const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        const carousel = new Swiper('.swiper-container', {
            direction: 'horizontal',
            loop: true,
            effect: 'fade',
            fadeEffect: { crossFade: true },
            speed: reduceMotion ? 0 : 1000,
            autoplay: reduceMotion ? false : { delay: 7000, disableOnInteraction: true, pauseOnMouseEnter: true },
            pagination: { el: '.swiper-pagination', clickable: true },
            navigation: { nextEl: '.swiper-button-next', prevEl: '.swiper-button-prev' },
            on: {
                init: function() { applyLazyHeroBackgrounds(this); },
                slideChangeTransitionStart: function() { applyLazyHeroBackgrounds(this); },
            },
        });

        // Never slide the booking form away while someone is filling it in.
        const form = document.getElementById('availability-form');
        if (form && carousel.autoplay) form.addEventListener('focusin', () => carousel.autoplay.stop());
    }

    function formatDate(dateStr) {
        if (!dateStr) return '';
        try { return new Date(dateStr).toISOString().slice(0,10); } catch(e) { return ''; }
    }

    function todayISO() {
        // Property-local date: UTC is already tomorrow in the Colombian evening.
        return new Date().toLocaleDateString('en-CA', { timeZone: 'America/Bogota' });
    }

    function buildWhatsAppText(locale, data) {
        const { apartmentId, checkin, checkout, guests, price } = data;
        const priceLine = price
            ? (locale === 'en' ? ` (rate shown: ${price})` : ` (tarifa mostrada: ${price})`)
            : '';
        if (!checkin) {
            return locale === 'en'
                ? "Hello! I'd like information about availability and rates."
                : '¡Hola! Quisiera información sobre disponibilidad y tarifas.';
        }
        if (locale === 'en') {
            return `Hello! I'm interested in booking ${apartmentId ? `Apartment ${apartmentId}` : 'an apartment'} from ${checkin} to ${checkout} for ${guests} guests.${priceLine}`.trim();
        }
        return `¡Hola! Estoy interesado en reservar ${apartmentId ? `el Apartamento ${apartmentId}` : 'un apartamento'} del ${checkin} al ${checkout} para ${guests} personas.${priceLine}`.trim();
    }

    function getLocale() {
        const html = document.documentElement;
        return (html && html.lang && html.lang.startsWith('en')) ? 'en' : 'es';
    }

    function getPhoneForLocale() {
        return BOOKING_PHONE;
    }

    // PRD-004: reject impossible dates/guest counts before a WhatsApp message is ever built.
    function validateAvailability(locale, { checkin, checkout, guests, apartmentId }) {
        const errors = []; // each: { text, fields } — fields get the red outline
        const add = (text, ...fields) => errors.push({ text, fields });
        const t = locale === 'en'
            ? {
                missing: (list) => `Almost there! Please fill in: ${list}.`,
                and: ' and ',
                fields: { checkin: 'check-in date', checkout: 'check-out date', guests: 'number of guests' },
                pastCheckin: 'Check-in date must be today or later.',
                order: 'Check-out date must be after check-in date.',
                guestsRange: 'Number of guests must be between 1 and 10.',
                capacity: (id, max) => `Apartment ${id} holds up to ${max} guests. Choose a smaller party or a different unit.`,
              }
            : {
                missing: (list) => `¡Ya casi! Te falta llenar: ${list}.`,
                and: ' y ',
                fields: { checkin: 'fecha de llegada', checkout: 'fecha de salida', guests: 'número de huéspedes' },
                pastCheckin: 'La fecha de llegada debe ser hoy o una fecha futura.',
                order: 'La fecha de salida debe ser posterior a la fecha de llegada.',
                guestsRange: 'El número de huéspedes debe estar entre 1 y 10.',
                capacity: (id, max) => `El Apartamento ${id} admite hasta ${max} personas. Elige un grupo más pequeño u otra unidad.`,
              };

        const missing = Object.entries({ checkin, checkout, guests }).filter(([, v]) => !v).map(([k]) => k);
        if (missing.length) {
            const names = missing.map((k) => t.fields[k]);
            const last = names.pop();
            add(t.missing(names.length ? names.join(', ') + t.and + last : last), ...missing);
        }
        if (checkin && checkin < todayISO()) add(t.pastCheckin, 'checkin');
        if (checkin && checkout && checkout <= checkin) add(t.order, 'checkout');

        const guestsNum = parseInt(guests, 10);
        if (!guests) return errors;
        if (!guestsNum || guestsNum < 1 || guestsNum > MAX_GUESTS_ANY_UNIT) {
            add(t.guestsRange, 'guests');
        } else if (apartmentId && UNIT_CAPACITY[apartmentId] && guestsNum > UNIT_CAPACITY[apartmentId]) {
            add(t.capacity(apartmentId, UNIT_CAPACITY[apartmentId]), 'guests', 'apartment');
        }
        return errors;
    }

    function ensureFormErrorBox(form) {
        let box = form.querySelector('.form-error');
        if (!box) {
            box = document.createElement('div');
            box.className = 'form-error';
            box.setAttribute('role', 'alert');
            box.setAttribute('aria-live', 'polite');
            form.appendChild(box);
        }
        return box;
    }

    function showFormErrors(form, errors) {
        const box = ensureFormErrorBox(form);
        box.replaceChildren(...errors.map((e) => {
            const p = document.createElement('p');
            p.textContent = e.text;
            return p;
        }));
        box.hidden = errors.length === 0;
        const bad = errors.flatMap((e) => e.fields);
        form.querySelectorAll('input, select').forEach((el) => {
            if (bad.includes(el.name)) el.setAttribute('aria-invalid', 'true');
            else el.removeAttribute('aria-invalid');
        });
        if (errors.length) box.scrollIntoView({ block: 'center' });
    }

    function attachAvailabilityHandler() {
        const form = document.querySelector('#availability-form');
        if (!form) return;
        // The browser's own "fill this in" bubble is easy to miss (or absent) on phones,
        // so the button looked dead. Show our message instead.
        form.noValidate = true;
        form.addEventListener('input', (e) => e.target.removeAttribute('aria-invalid'));
        // The calendars start at dates that make sense: today, and the day after arriving.
        const arrive = form.querySelector('[name="checkin"]'), leave = form.querySelector('[name="checkout"]');
        const nextDay = (iso) => { const d = new Date(iso); d.setUTCDate(d.getUTCDate() + 1); return d.toISOString().slice(0, 10); };
        const limitDates = () => { arrive.min = todayISO(); leave.min = nextDay(arrive.value > arrive.min ? arrive.value : arrive.min); };
        arrive.addEventListener('change', limitDates);
        limitDates();
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            const checkin = formatDate(form.querySelector('[name="checkin"]').value);
            const checkout = formatDate(form.querySelector('[name="checkout"]').value);
            const guests = form.querySelector('[name="guests"]').value || '';
            const apartmentId = form.querySelector('[name="apartment"]').value || '';
            const locale = getLocale();

            const errors = validateAvailability(locale, { checkin, checkout, guests, apartmentId });
            if (errors.length) {
                showFormErrors(form, errors);
                return;
            }
            showFormErrors(form, []);

            const price = apartmentId && pricingByUnit ? pricingByUnit[apartmentId] : null;
            const text = encodeURIComponent(buildWhatsAppText(locale, { apartmentId, checkin, checkout, guests, price }));
            const phone = getPhoneForLocale();
            // PRD-007: only counts genuinely valid submissions (past the errors.length
            // check above) — a rejected submission isn't a real funnel event.
            trackEvent('availability_submit', { apartment: apartmentId || 'any', guests });
            if (window.contarWhatsApp) window.contarWhatsApp('formulario');
            const button = form.querySelector('[type="submit"]'), label = Array.from(button.childNodes);
            button.textContent = locale === 'en' ? 'Opening WhatsApp…' : 'Abriendo WhatsApp…';
            button.disabled = true;
            setTimeout(() => { button.replaceChildren(...label); button.disabled = false; }, 2500);
            window.open(`https://wa.me/${phone}?text=${text}`, '_blank', 'noopener');
        });
    }

    function ensureFloatingWhatsApp() {
        if (document.querySelector('.whatsapp-float')) return;
        const a = document.createElement('a');
        a.className = 'whatsapp-float';
        a.href = `https://wa.me/${getPhoneForLocale()}?text=${encodeURIComponent(buildWhatsAppText(getLocale(), {}))}`;
        a.target = '_blank';
        a.rel = 'noopener noreferrer';
        a.setAttribute('aria-label', 'WhatsApp');
        a.dataset.ctaLocation = 'floating_button';
        a.innerHTML = '<i class="fab fa-whatsapp"></i>';
        document.body.appendChild(a);
    }

    // PRD-004: assets/data/pricing.json carries owner-supplied nightly rates. Until the
    // owner fills them in every price is null, so we deliberately render nothing rather
    // than ship a visible table full of "TBD" to guests — see docs/prds/PRD-004.
    function loadPricing() {
        if (!THIS_SCRIPT_URL) return;
        let dataUrl;
        try {
            dataUrl = new URL('../data/pricing.json', THIS_SCRIPT_URL).href;
        } catch (e) {
            return;
        }
        fetch(dataUrl).then((r) => (r.ok ? r.json() : null)).then((data) => {
            if (!data || !Array.isArray(data.units) || !Array.isArray(data.seasons)) return;
            const hasRealPrice = data.seasons.some((s) => s.studioPricePerNight != null || s.apartmentPricePerNight != null);
            if (!hasRealPrice) return; // nothing to show yet

            const byId = {};
            data.units.forEach((u) => {
                const season = data.seasons[0];
                const nightly = u.type === 'studio' ? season.studioPricePerNight : season.apartmentPricePerNight;
                if (nightly != null) byId[u.id] = `${nightly} ${data.currency || 'COP'}/${getLocale() === 'en' ? 'night' : 'noche'}`;
            });
            pricingByUnit = byId;
            renderPricingTable(data);
        }).catch(() => { /* offline or file:// — keep the existing static CTA */ });
    }

    function renderPricingTable(data) {
        const mount = document.querySelector('#pricing-table');
        if (!mount) return;
        const locale = getLocale();
        const rows = data.seasons.map((season) => {
            const label = (season.label && season.label[locale]) || season.id;
            const studio = season.studioPricePerNight != null ? `${season.studioPricePerNight} ${data.currency}` : '—';
            const apt = season.apartmentPricePerNight != null ? `${season.apartmentPricePerNight} ${data.currency}` : '—';
            return `<tr><th scope="row">${label}</th><td>${studio}</td><td>${apt}</td></tr>`;
        }).join('');
        const studioHead = locale === 'en' ? 'Studio (101–104)' : 'Apartaestudio (101–104)';
        const aptHead = locale === 'en' ? 'Apartment (201–202)' : 'Apartamento (201–202)';
        mount.innerHTML = `<table class="pricing-rates-table"><thead><tr><th scope="col"></th><th scope="col">${studioHead}</th><th scope="col">${aptHead}</th></tr></thead><tbody>${rows}</tbody></table>`;
        mount.hidden = false;
    }

    // PRD-007: every WhatsApp CTA on the page (hero, apartment cards, pricing,
    // footer, sticky mobile bar, plus the floating button) fires the same event
    // with a cta_location so conversions can be compared by placement. Uses
    // data-cta-location where set on the markup, falls back to the element's
    // visible text for the few links that don't carry it.
    function attachCtaTracking() {
        document.querySelectorAll('a[href*="wa.me"]').forEach((el) => {
            el.addEventListener('click', () => {
                trackEvent('whatsapp_click', {
                    cta_location: el.dataset.ctaLocation || el.textContent.trim().slice(0, 40) || 'unknown',
                });
            });
        });
    }

    function attachLanguageSwitchTracking() {
        document.querySelectorAll('.language-selector a:not(.active)').forEach((el) => {
            el.addEventListener('click', () => {
                trackEvent('language_switch', { to: getLocale() === 'es' ? 'en' : 'es' });
            });
        });
    }

    function attachScrollCue() {
        const cue = document.querySelector('.scroll-cue');
        if (!cue) return;
        const update = () => cue.classList.toggle('is-hidden', window.scrollY > 60);
        window.addEventListener('scroll', update, { passive: true });
        update();
    }

    // Tap a photo to see it large; arrows, swipe or the keyboard move through its set.
    function initPhotoViewer() {
        const sets = Array.from(document.querySelectorAll('.gallery-grid, .terrace-moments, .unit-photos'))
            .map((set) => Array.from(set.querySelectorAll('img'))).filter((set) => set.length);
        if (!sets.length || typeof HTMLDialogElement === 'undefined') return;
        const es = getLocale() === 'es';
        const dialog = document.createElement('dialog');
        dialog.className = 'photo-viewer';
        dialog.setAttribute('aria-label', es ? 'Foto ampliada' : 'Enlarged photo');
        const button = (name, symbol, label) => {
            const el = document.createElement('button');
            el.type = 'button';
            el.className = 'photo-viewer-' + name;
            el.textContent = symbol;
            el.setAttribute('aria-label', label);
            return el;
        };
        const image = document.createElement('img');
        const caption = document.createElement('p');
        caption.setAttribute('aria-live', 'polite');
        const close = button('close', '\u00d7', es ? 'Cerrar' : 'Close');
        const prev = button('prev', '\u2039', es ? 'Foto anterior' : 'Previous photo');
        const next = button('next', '\u203a', es ? 'Foto siguiente' : 'Next photo');
        dialog.append(image, caption, prev, next, close);
        document.body.appendChild(dialog);

        let set = [];
        let index = 0;
        const show = (i) => {
            index = (i + set.length) % set.length;
            image.src = set[index].src; // the full original, not the light copy shown on the page
            image.alt = set[index].alt;
            caption.textContent = `${set[index].alt} (${index + 1}/${set.length})`;
        };
        prev.addEventListener('click', () => show(index - 1));
        next.addEventListener('click', () => show(index + 1));
        close.addEventListener('click', () => dialog.close());
        dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });
        dialog.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowLeft') show(index - 1);
            if (e.key === 'ArrowRight') show(index + 1);
        });
        let startX = null;
        dialog.addEventListener('touchstart', (e) => {
            startX = e.touches.length === 1 ? e.touches[0].clientX : null;
        }, { passive: true });
        dialog.addEventListener('touchend', (e) => {
            if (startX === null) return;
            const moved = e.changedTouches[0].clientX - startX;
            if (Math.abs(moved) > 45) show(index + (moved < 0 ? 1 : -1));
            startX = null;
        });

        sets.forEach((photos) => photos.forEach((photo, i) => {
            const open = document.createElement('button');
            open.type = 'button';
            open.className = 'photo-open';
            open.setAttribute('aria-label', (es ? 'Ampliar foto: ' : 'Enlarge photo: ') + photo.alt);
            photo.replaceWith(open);
            open.appendChild(photo);
            open.addEventListener('click', () => { set = photos; show(i); dialog.showModal(); });
        }));

        // Apartment cards show six photos; the sixth says how many more the viewer holds.
        document.querySelectorAll('.unit-photos').forEach((unit) => {
            const extra = unit.children.length - 6;
            if (extra < 1) return;
            unit.classList.add('has-more');
            unit.children[5].dataset.more = '+' + extra;
        });
    }

    // Show one group of gallery photos at a time; without JavaScript they all show.
    function initGalleryTabs() {
        const groups = Array.from(document.querySelectorAll('.gallery-group'));
        if (groups.length < 2) return;
        const tabs = document.createElement('div');
        tabs.className = 'gallery-tabs';
        const buttons = groups.map((group) => {
            const heading = group.querySelector('h3');
            const button = document.createElement('button');
            button.type = 'button';
            button.textContent = heading.textContent;
            heading.hidden = true;
            button.addEventListener('click', () => select(group));
            tabs.appendChild(button);
            return button;
        });
        const select = (chosen) => groups.forEach((group, i) => {
            group.hidden = group !== chosen;
            buttons[i].setAttribute('aria-pressed', String(group === chosen));
        });
        groups[0].before(tabs);
        select(groups[0]);
    }

    // On phones the nearby places open with a tap; otherwise they fill more than two screens.
    function initAttractionFolds() {
        if (!window.matchMedia('(max-width: 768px)').matches) return;
        document.querySelectorAll('.attraction-category').forEach((category) => {
            const heading = category.querySelector('h3'), items = category.querySelector('.attraction-items');
            if (!heading || !items) return;
            const button = document.createElement('button');
            button.type = 'button';
            button.append(...heading.childNodes);
            heading.appendChild(button);
            category.classList.add('is-fold');
            const open = (yes) => { items.hidden = !yes; button.setAttribute('aria-expanded', String(yes)); };
            button.addEventListener('click', () => open(items.hidden));
            open(false);
        });
    }

    // "How many are you?": leaves only the apartments where the group fits.
    // Without JavaScript every apartment shows.
    function initGroupPicker() {
        const compare = document.querySelector('#apartments .compare');
        const types = Array.from(document.querySelectorAll('#apartments .apartment-type'));
        if (!compare || types.length < 2) return;
        const es = getLocale() !== 'en';
        const studios = ['101', '102', '103', '104'], large = ['201', '202'];
        const options = es ? [
            { label: '1 a 6', units: studios, note: 'Caben en un apartaestudio: 5 o 6 personas, según la unidad. Si quieren más espacio, miren también los de 7 a 10.' },
            { label: '7 a 10', units: large, note: 'El 201 y el 202 reciben hasta 10 personas juntas.' },
            { label: 'Más de 10', units: studios.concat(large), note: 'Pueden tomar varios apartamentos en la misma casa. Escríbenos y te ayudamos a repartirse.', ask: 'Consultar para un grupo grande', text: '¡Hola! Somos más de 10 personas y queremos consultar varios apartamentos.' },
            { label: 'Ver todos', units: studios.concat(large), note: '' }
        ] : [
            { label: '1 to 6', units: studios, note: 'You fit in a studio apartment: 5 or 6 people, depending on the unit. For more space, see the ones for 7 to 10 too.' },
            { label: '7 to 10', units: large, note: '201 and 202 each host up to 10 people together.' },
            { label: 'More than 10', units: studios.concat(large), note: 'You can take several apartments in the same house. Message us and we will help you split up.', ask: 'Ask for a large group', text: 'Hi! We are more than 10 people and would like to ask about several apartments.' },
            { label: 'See all', units: studios.concat(large), note: '' }
        ];
        const picker = document.createElement('div');
        picker.className = 'group-picker';
        const title = document.createElement('h3');
        title.textContent = es ? '¿Cuántos son?' : 'How many are you?';
        const tabs = document.createElement('div');
        tabs.className = 'gallery-tabs';
        const note = document.createElement('p');
        note.setAttribute('role', 'status');
        const ask = document.createElement('a');
        ask.className = 'cta-button primary';
        ask.dataset.ctaLocation = 'large-group';
        ask.target = '_blank';
        ask.rel = 'noopener noreferrer';
        const select = (chosen) => {
            options.forEach((o) => o.button.setAttribute('aria-pressed', String(o === chosen)));
            types.forEach((type) => {
                const cards = Array.from(type.querySelectorAll('.apartment'));
                cards.forEach((card) => { card.hidden = !chosen.units.includes(card.id.replace('apto-', '')); });
                type.hidden = cards.every((card) => card.hidden);
            });
            note.textContent = chosen.note;
            ask.hidden = !chosen.ask;
            if (chosen.ask) {
                ask.textContent = chosen.ask;
                ask.href = `https://wa.me/${getPhoneForLocale()}?text=${encodeURIComponent(chosen.text)}`;
            }
        };
        options.forEach((o) => {
            o.button = document.createElement('button');
            o.button.type = 'button';
            o.button.textContent = o.label;
            o.button.addEventListener('click', () => select(o));
            tabs.appendChild(o.button);
        });
        picker.append(title, tabs, note, ask);
        compare.after(picker);
        select(options[3]);
    }

    // The menu capsule marks the section on screen and keeps its link in view on phones.
    function initActiveMenu() {
        const menu = document.querySelector('.quick-links');
        if (!menu || !('IntersectionObserver' in window)) return;
        const links = new Map();
        menu.querySelectorAll('a[href^="#"]').forEach((a) => {
            const target = document.getElementById(a.hash.slice(1));
            if (target) links.set(target, a);
        });
        const onScreen = new Set();
        const watcher = new IntersectionObserver((entries) => {
            entries.forEach((e) => { if (e.isIntersecting) onScreen.add(e.target); else onScreen.delete(e.target); });
            const current = Array.from(links.keys()).find((target) => onScreen.has(target));
            links.forEach((a, target) => {
                if (target !== current) { a.removeAttribute('aria-current'); return; }
                a.setAttribute('aria-current', 'true');
                menu.scrollTo({ left: a.offsetLeft - menu.offsetLeft - (menu.clientWidth - a.offsetWidth) / 2, behavior: 'smooth' });
            });
        }, { rootMargin: '-40% 0px -55% 0px' });
        links.forEach((a, target) => watcher.observe(target));
    }

    // Headings, cards and photos rise gently the first time they come on screen.
    function initReveal() {
        if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        const groups = 'main section > h2, .compare, .apartment-type > h3, .apartment .media-gallery, .apartment .unit-photos, .highlights-grid > *, .terrace-moments > *, ' +
            '.why-layout > img, .why-layout li, .tour-banner > *, .amenities-column, .event-card, .attraction-item, .gallery-grid > *';
        const items = Array.from(document.querySelectorAll(groups)).filter((el) => !el.id && el.getBoundingClientRect().top > window.innerHeight);
        const done = (el) => { el.classList.remove('reveal', 'is-shown'); el.style.removeProperty('--wait'); };
        const watcher = new IntersectionObserver((entries) => {
            entries.filter((e) => e.isIntersecting).forEach((e, i) => {
                watcher.unobserve(e.target);
                e.target.style.setProperty('--wait', Math.min(i, 5) * 90 + 'ms');
                e.target.classList.add('is-shown');
                setTimeout(done, 1600, e.target); // Leave the element's own hover effects alone afterwards
            });
        }, { rootMargin: '0px 0px -8% 0px' });
        items.forEach((el) => { el.classList.add('reveal'); watcher.observe(el); });
    }

    document.addEventListener('DOMContentLoaded', function() {
        initActiveMenu();
        document.addEventListener('touchstart', () => {}, { passive: true }); // iPhones only show :active styles with this
        initGalleryTabs();
        initGroupPicker();
        initAttractionFolds();
        initPhotoViewer();
        attachScrollCue();
        initAnalytics();
        initHeroCarousel();
        attachAvailabilityHandler();
        ensureFloatingWhatsApp();
        loadPricing();
        attachCtaTracking();
        attachLanguageSwitchTracking();
        initReveal();
    });
})();
