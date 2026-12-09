/* Upcore V4.1 motion + interaction layer. Vanilla JS, no dependencies.
   Principles: transform/opacity only, pause when off-screen or hidden, settle instead of
   looping forever, user can pause long loops (WCAG 2.2.2), full static fallback for
   reduced motion. */
(function () {
  'use strict';
  window.__v4 = true;
  var doc = document.documentElement;
  doc.classList.remove('no-js');
  doc.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hover = window.matchMedia('(hover:hover)').matches;
  var hasIO = 'IntersectionObserver' in window;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var onView = function (el, fn, opts) {
    if (!hasIO) { fn(); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { fn(); io.disconnect(); } }); }, opts || { threshold: 0.25 });
    io.observe(el);
  };
  var visible = function (el) { return !el.classList.contains('is-off') && !document.hidden; };

  /* ---------------- Fonts ready: hero words animate in the real font ---------------- */
  var fontsGo = function () { doc.classList.add('fonts-ready'); };
  if (reduce || !document.fonts) fontsGo();
  else Promise.race([document.fonts.ready, new Promise(function (r) { setTimeout(r, 700); })]).then(fontsGo);

  /* ---------------- Off-screen pause for every animated region ---------------- */
  if (hasIO) {
    var offIO = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('is-off', !e.isIntersecting); }); });
    $$('.band, .hero, .fw, .fw-single, .flow, .run').forEach(function (el) { offIO.observe(el); });
  }

  /* ---------------- Scroll: nav state, progress, sticky mobile CTA ---------------- */
  var nav = $('.nav'), mcta = $('.mcta'), prog = $('.progress');
  var endZone = false, ticking = false, scrollFns = [];
  var onScroll = function () {
    var y = window.scrollY, h = doc.scrollHeight - window.innerHeight;
    if (nav) nav.classList.toggle('is-scrolled', y > 8);
    if (mcta) mcta.classList.toggle('show', y > window.innerHeight * 0.8 && !endZone && !(nav && nav.classList.contains('menu-open')));
    if (prog) prog.style.transform = 'scaleX(' + (h > 0 ? (y / h).toFixed(4) : 0) + ')';
    scrollFns.forEach(function (f) { f(); });
    ticking = false;
  };
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  if (hasIO && mcta) {
    var ends = $$('.cta-band, .foot');
    var endIO = new IntersectionObserver(function () {
      endZone = ends.some(function (el) { var r = el.getBoundingClientRect(); return r.top < window.innerHeight && r.bottom > 0; });
      onScroll();
    });
    ends.forEach(function (el) { endIO.observe(el); });
  }

  /* ---------------- Nav: disclosure dropdowns + mobile menu ---------------- */
  var items = $$('.nav-menu > li');
  var closeAll = function (except) {
    items.forEach(function (li) { if (li === except) return; li.classList.remove('open'); var b = li.querySelector('button'); if (b) b.setAttribute('aria-expanded', 'false'); });
  };
  items.forEach(function (li) {
    var btn = li.querySelector('button');
    if (!btn) return;
    var t = 0;
    var open = function (v) { li.classList.toggle('open', v); btn.setAttribute('aria-expanded', v ? 'true' : 'false'); if (v) closeAll(li); };
    btn.addEventListener('click', function (e) { e.stopPropagation(); open(!li.classList.contains('open')); });
    if (hover) {
      li.addEventListener('mouseenter', function () { if (window.innerWidth > 1100) { clearTimeout(t); open(true); } });
      li.addEventListener('mouseleave', function () { if (window.innerWidth > 1100) { t = setTimeout(function () { open(false); }, 140); } });
    }
    li.addEventListener('keydown', function (e) { if (e.key === 'Escape') { open(false); btn.focus(); } });
    li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget) && window.innerWidth > 1100) open(false); });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.nav-menu')) closeAll(); });
  var burger = $('.nav-burger');
  var setMenu = function (v) {
    if (!nav) return;
    nav.style.setProperty('--navb', nav.getBoundingClientRect().bottom + 'px');
    nav.classList.toggle('menu-open', v);
    if (burger) { burger.setAttribute('aria-expanded', v ? 'true' : 'false'); burger.setAttribute('aria-label', v ? 'Close menu' : 'Open menu'); }
    document.body.style.overflow = v ? 'hidden' : '';
    onScroll();
  };
  if (burger) burger.addEventListener('click', function () { setMenu(!nav.classList.contains('menu-open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav && nav.classList.contains('menu-open')) { setMenu(false); burger.focus(); } });
  $$('.nav-menu a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* ---------------- Headline word split ---------------- */
  // Desktop only (2026-12-09): on phones the headline shows at once instead of waiting for this script and the font.
  var phone = window.matchMedia && matchMedia('(max-width: 760px)').matches;
  $$('[data-split]').forEach(function (h) {
    if (phone) return;
    var i = 0;
    h.setAttribute('aria-label', h.textContent.replace(/\s+/g, ' ').trim());
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span'); w.className = 'w'; w.setAttribute('aria-hidden', 'true');
            var s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
            w.appendChild(s); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(h);
    h.classList.add('is-split');
  });

  /* ---------------- Reveal on view ---------------- */
  var revealTargets = $$('[data-reveal], .ul-draw');
  if (reduce || !hasIO) revealTargets.forEach(function (el) { el.classList.add('is-in'); });
  else {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); rio.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealTargets.forEach(function (el) { rio.observe(el); });
  }

  /* ---------------- Spotlight (transform, rAF-throttled) + magnetic buttons ---------------- */
  if (!reduce && hover) {
    $$('.band').forEach(function (b) {
      var spot = b.querySelector('.spot');
      if (!spot) return;
      var raf = 0, lx = 0, ly = 0;
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect(); lx = e.clientX - r.left; ly = e.clientY - r.top;
        if (!raf) raf = requestAnimationFrame(function () { raf = 0; spot.style.transform = 'translate3d(' + lx + 'px,' + ly + 'px,0)'; });
      }, { passive: true });
    });
    $$('[data-magnetic]').forEach(function (btn) {
      btn.addEventListener('pointermove', function (e) {
        var r = btn.getBoundingClientRect();
        btn.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.14) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.22) + 'px)';
      });
      btn.addEventListener('pointerleave', function () { btn.style.transform = ''; });
    });
  }

  /* ---------------- FAQ: native animation where supported, guarded JS fallback ---------------- */
  var nativeDetails = window.CSS && CSS.supports && CSS.supports('interpolate-size', 'allow-keywords');
  if (!reduce && !nativeDetails) $$('.faq details').forEach(function (d) {
    var s = d.querySelector('summary'), a = d.querySelector('.ans');
    s.addEventListener('click', function (e) {
      e.preventDefault();
      if (a._busy) return; a._busy = true;
      var done = function () { a._busy = false; };
      if (d.open) {
        var an = a.animate([{ height: a.offsetHeight + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 260, easing: 'cubic-bezier(.4,0,1,1)' });
        an.onfinish = function () { d.open = false; done(); };
      } else {
        d.open = true;
        a.animate([{ height: '0px', opacity: 0 }, { height: a.offsetHeight + 'px', opacity: 1 }], { duration: 360, easing: 'cubic-bezier(.16,1,.3,1)' }).onfinish = done;
      }
    });
  });

  /* ---------------- Generic tabs (segment pages) + chip deep links ---------------- */
  $$('[role="tablist"]:not(.fw-tabs)').forEach(function (list) {
    var tabs = $$('[role="tab"]', list);
    var select = function (t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1;
        var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.classList.toggle('on', on);
      });
      if (focus) t.focus();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight') select(tabs[(i + 1) % tabs.length], true);
        if (e.key === 'ArrowLeft') select(tabs[(i - 1 + tabs.length) % tabs.length], true);
      });
    });
    $$('a[data-tab]').forEach(function (a) {
      a.addEventListener('click', function () { var t = document.getElementById('t-' + a.getAttribute('data-tab')); if (t) select(t); });
    });
    var hash = (location.hash || '').replace('#', '');
    if (hash) { var ht = document.getElementById('t-' + hash); if (ht) select(ht); }
  });


  if (window.scrollY > 0) onScroll(); // at the top of the page there is nothing to update, and reading the page height here forced a full layout during load
})();

/* Consent Mode v2 banner. Defaults are set in <head> before GTM; this only records a choice.
   Shown automatically to visitors whose timezone is in Europe (UK/EEA/CH defaults are denied),
   and to anyone who clicks "Cookie settings" in the footer. */
(function () {
  'use strict';
  var KEY = 'upc_consent';
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function apply(v) {
    try { localStorage.setItem(KEY, v); } catch (e) { /* storage unavailable */ }
    window.dataLayer = window.dataLayer || [];
    (function () { dataLayer.push(arguments); })('consent', 'update', { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
    dataLayer.push({ event: 'consent_update', consent_choice: v });
  }
  var box = null, opener = null;
  function close() { if (box) box.hidden = true; document.documentElement.classList.remove('consent-open'); if (opener && opener.focus) opener.focus(); opener = null; }
  function open(from) {
    opener = from || null;
    if (!box) {
      box = document.createElement('section');
      box.className = 'consent';
      box.setAttribute('aria-labelledby', 'consent-h');
      box.innerHTML = '<h2 id="consent-h">Cookies on upcoretech.com</h2>'
        + '<p>We use analytics and advertising cookies to measure how the site is used and which campaigns bring visitors. You can change this at any time under Cookie settings. <a href="/privacy#cookies">Privacy policy</a></p>'
        + '<div class="consent-btns"><button type="button" data-consent="denied">Decline</button><button type="button" data-consent="granted">Accept</button></div>';
      box.addEventListener('click', function (e) {
        var b = e.target.closest('[data-consent]');
        if (b) { apply(b.getAttribute('data-consent')); close(); }
      });
      box.addEventListener('keydown', function (e) { if (e.key === 'Escape' && stored()) close(); });
      document.body.appendChild(box);
    }
    box.hidden = false;
    document.documentElement.classList.add('consent-open');
    if (from) { var f = box.querySelector('button'); if (f) f.focus(); }
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-consent-open]');
    if (t) { e.preventDefault(); open(t); }
  });
  var tz = '';
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { /* old browser */ }
  var europe = /^Europe\//.test(tz) || /^Atlantic\/(Reykjavik|Canary|Madeira|Faroe|Azores)$/.test(tz);
  if ((window.upcGTM || window.upcConsentBanner) && europe && !stored()) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { open(); });
    else open();
  }
})();
