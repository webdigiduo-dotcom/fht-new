/* Forest Hills at Tala — v3 interactions (vanilla, no dependencies) */
(function () {
  'use strict';

  var BOOK_URL = 'https://www.swiftbook.io/inst/#home?propertyId=803NTYk87LdaUKE3xW6HAKM1N2x9UGQMGfSbJaBX6Hs4sq5NA==&JDRN=Y';
  var WA_NUMBER = '919819202000';
  var EMAIL = 'info@foresthillstala.com';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var body = document.body;

  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function on(el, ev, fn, opt) { if (el) el.addEventListener(ev, fn, opt); }
  // GA4/GTM key events (pushed to dataLayer; GTM container ID goes in _build/data.py)
  window.dataLayer = window.dataLayer || [];
  function track(ev, extra) { var o = { event: ev, page_path: location.pathname }; for (var k in extra) o[k] = extra[k]; window.dataLayer.push(o); }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('swiftbook.io') > -1) track('book_now_click', { link_text: (a.textContent || '').trim() });
    else if (h.indexOf('tel:') === 0) track('call_click', { phone: h.slice(4) });
    else if (h.indexOf('wa.me') > -1) track('whatsapp_click', {});
  }, true);
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function fmtDate(v) {
    if (!v) return '';
    var d = new Date(v + 'T00:00:00');
    if (isNaN(d)) return v;
    return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  function isoDate(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function waLink(text) { return 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(text); }

  /* ---------- Scroll state (header, topbar, back-to-top) ---------- */
  var ticking = false;
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    body.classList.toggle('is-scrolled', y > 60);
    body.classList.toggle('is-scrolled-far', y > 900);
    parallax();
    ticking = false;
  }
  on(window, 'scroll', function () { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });

  /* ---------- Parallax backgrounds ---------- */
  var plx = $$('[data-parallax]');
  function parallax() {
    if (reduce || !plx.length) return;
    var vh = window.innerHeight;
    plx.forEach(function (el) {
      var r = el.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = (r.top + r.height / 2 - vh / 2) / (vh + r.height);
      el.style.transform = 'translate3d(0,' + (p * -18).toFixed(2) + '%,0)';
    });
  }
  onScroll();

  /* ---------- Desktop dropdowns ---------- */
  var hdr = $('.hdr');
  $$('.has-dd').forEach(function (li) {
    var btn = $('button', li);
    function open() { li.classList.add('is-open'); if (btn) btn.setAttribute('aria-expanded', 'true'); hdr && hdr.classList.add('is-open-dd'); }
    function close() { li.classList.remove('is-open'); if (btn) btn.setAttribute('aria-expanded', 'false'); if (hdr && !$('.has-dd.is-open') && !li.matches(':hover')) hdr.classList.remove('is-open-dd'); }
    on(li, 'mouseenter', open);
    on(li, 'mouseleave', function () { li.classList.remove('is-open'); if (btn) btn.setAttribute('aria-expanded', 'false'); hdr && hdr.classList.remove('is-open-dd'); });
    on(btn, 'click', function () { li.classList.contains('is-open') ? close() : open(); });
    on(li, 'focusout', function (e) { if (!li.contains(e.relatedTarget)) close(); });
    on(li, 'keydown', function (e) { if (e.key === 'Escape') { close(); btn && btn.focus(); } });
  });

  /* ---------- Mobile menu ---------- */
  var mnav = $('#mnav');
  function setMenu(open) {
    if (!mnav) return;
    mnav.classList.toggle('is-open', open);
    mnav.setAttribute('aria-hidden', open ? 'false' : 'true');
    body.classList.toggle('no-scroll', open);
    $$('[data-menu-open]').forEach(function (b) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); });
    if (open) { var c = $('[data-menu-close]', mnav); c && c.focus(); }
    else { var o = $('.hdr [data-menu-open]'); o && o.offsetParent && o.focus(); }
  }
  on(document, 'keydown', function (e) {
    if (e.key === 'Escape' && mnav && mnav.classList.contains('is-open')) setMenu(false);
  });
  $$('[data-menu-open]').forEach(function (b) { on(b, 'click', function () { setMenu(true); }); });
  $$('[data-menu-close]').forEach(function (b) { on(b, 'click', function () { setMenu(false); }); });
  $$('.mnav__list > li > button').forEach(function (b) {
    on(b, 'click', function () {
      var li = b.parentElement, open = !li.classList.contains('is-open');
      li.classList.toggle('is-open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  $$('#mnav a').forEach(function (a) { on(a, 'click', function () { setMenu(false); }); });

  /* ---------- Hero slider ---------- */
  var hero = $('[data-hero]');
  if (hero) {
    var slides = $$('.hero__slide', hero), texts = $$('.hero__text', hero);
    var curEl = $('[data-hero-cur]', hero), bar = $('.hero__bar i', hero), cap = $('[data-hero-cap]', hero);
    var idx = 0, timer, DUR = 7000;
    if (bar) bar.style.setProperty('--dur', DUR + 'ms');
    function go(n) {
      idx = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.classList.toggle('is-active', i === idx); s.setAttribute('aria-hidden', i === idx ? 'false' : 'true'); });
      texts.forEach(function (t, i) { t.classList.toggle('is-active', i === idx); t.setAttribute('aria-hidden', i === idx ? 'false' : 'true'); });
      // lazy-load next slide image
      var nx = slides[(idx + 1) % slides.length]; var im = nx && $('img[data-src]', nx);
      if (im) { im.src = im.getAttribute('data-src'); im.removeAttribute('data-src'); }
      if (curEl) curEl.textContent = pad(idx + 1);
      if (cap) cap.textContent = slides[idx].getAttribute('data-cap') || '';
      if (bar) { bar.classList.remove('is-run'); void bar.offsetWidth; if (!reduce) bar.classList.add('is-run'); }
      restart();
    }
    function restart() { clearTimeout(timer); if (!reduce) timer = setTimeout(function () { go(idx + 1); }, DUR); }
    on($('[data-hero-prev]', hero), 'click', function () { go(idx - 1); });
    on($('[data-hero-next]', hero), 'click', function () { go(idx + 1); });
    on(document, 'visibilitychange', function () { if (document.hidden) clearTimeout(timer); else restart(); });
    go(0);
  }

  /* ---------- Booking bar ---------- */
  $$('[data-bookbar]').forEach(function (form) {
    var ci = $('[name="checkin"]', form), co = $('[name="checkout"]', form);
    var today = new Date(), tmr = new Date(); tmr.setDate(today.getDate() + 1);
    if (ci) { ci.min = isoDate(today); if (!ci.value) ci.value = isoDate(today); }
    if (co) { co.min = isoDate(tmr); if (!co.value) co.value = isoDate(tmr); }
    on(ci, 'change', function () {
      if (!ci.value) return;
      var d = new Date(ci.value + 'T00:00:00'); d.setDate(d.getDate() + 1);
      co.min = isoDate(d);
      if (!co.value || co.value <= ci.value) co.value = isoDate(d);
    });
    // guests popover
    var gBtn = $('.bookbar__guests-btn', form), pop = $('.guests-pop', form);
    var counts = { adults: 2, children: 0, rooms: 1 };
    function label() {
      var t = counts.adults + ' Adult' + (counts.adults > 1 ? 's' : '');
      if (counts.children) t += ', ' + counts.children + ' Child' + (counts.children > 1 ? 'ren' : '');
      t += ' · ' + counts.rooms + ' Room' + (counts.rooms > 1 ? 's' : '');
      if (gBtn) gBtn.textContent = t;
    }
    function setPop(open) { if (!pop) return; pop.classList.toggle('is-open', open); gBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    on(gBtn, 'click', function (e) { e.stopPropagation(); setPop(!pop.classList.contains('is-open')); });
    on(document, 'click', function (e) { if (pop && !pop.contains(e.target) && e.target !== gBtn) setPop(false); });
    on(pop, 'keydown', function (e) { if (e.key === 'Escape') { setPop(false); gBtn.focus(); } });
    $$('[data-count-key]', form).forEach(function (row) {
      var key = row.getAttribute('data-count-key'), out = $('output', row);
      var min = +row.getAttribute('data-min'), max = +row.getAttribute('data-max');
      $$('button', row).forEach(function (b) {
        on(b, 'click', function () {
          counts[key] = Math.max(min, Math.min(max, counts[key] + (+b.getAttribute('data-step'))));
          out.textContent = counts[key]; label();
        });
      });
    });
    on($('.guests-pop__done', form), 'click', function () { setPop(false); gBtn.focus(); });
    label();
    function summary() {
      return 'Hello Forest Hills, I would like to check availability.\n' +
        'Check-in: ' + fmtDate(ci && ci.value) + '\nCheck-out: ' + fmtDate(co && co.value) +
        '\nGuests: ' + (gBtn ? gBtn.textContent : '');
    }
    on(form, 'submit', function (e) {
      e.preventDefault();
      window.open(BOOK_URL, '_blank', 'noopener');
    });
    var waA = $('[data-bookbar-wa]', form.parentElement);
    on(waA, 'click', function (e) { e.preventDefault(); window.open(waLink(summary()), '_blank', 'noopener'); });
  });

  /* ---------- Tabs (generic) ---------- */
  $$('[data-tabs]').forEach(function (root) {
    var tabs = $$('[role="tab"]', root);
    function select(t, focus) {
      tabs.forEach(function (x) {
        var sel = x === t, panel = document.getElementById(x.getAttribute('aria-controls'));
        x.setAttribute('aria-selected', sel ? 'true' : 'false');
        x.tabIndex = sel ? 0 : -1;
        if (panel) {
          if (sel) {
            panel.hidden = false;
            panel.classList.remove('is-anim'); void panel.offsetWidth; panel.classList.add('is-anim');
            panel.classList.add('is-active');
          } else {
            if (root.hasAttribute('data-tabs-keep')) panel.classList.remove('is-active');
            else panel.hidden = true;
          }
        }
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      on(t, 'click', function () { select(t); });
      if (root.hasAttribute('data-tabs-hover')) on(t, 'mouseenter', function () { if (window.matchMedia('(hover: hover)').matches) select(t); });
      on(t, 'keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowRight' || k === 'ArrowDown') n = tabs[(i + 1) % tabs.length];
        if (k === 'ArrowLeft' || k === 'ArrowUp') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (k === 'Home') n = tabs[0];
        if (k === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  });

  /* ---------- Mini image sliders ---------- */
  $$('[data-mini]').forEach(function (m) {
    var imgs = $$('img', m), i = 0, cnt = $('.mini__count', m.parentElement) || $('.mini__count', m);
    if (imgs.length < 2) { var ui = $('.mini__ui', m); if (ui) $('.mini__btns', ui) && ($('.mini__btns', ui).style.display = 'none'); }
    function show(n) {
      i = (n + imgs.length) % imgs.length;
      imgs.forEach(function (im, k) {
        if (k === i && im.getAttribute('data-src')) { im.src = im.getAttribute('data-src'); im.removeAttribute('data-src'); }
        im.classList.toggle('is-active', k === i);
      });
      if (cnt) cnt.textContent = pad(i + 1) + ' / ' + pad(imgs.length);
    }
    on($('[data-mini-prev]', m), 'click', function () { show(i - 1); });
    on($('[data-mini-next]', m), 'click', function () { show(i + 1); });
    // swipe
    var sx = null;
    on(m, 'touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    on(m, 'touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); sx = null; });
    show(0);
  });

  /* ---------- Carousels ---------- */
  $$('[data-car]').forEach(function (car) {
    var track = $('.car__track', car), items = Array.prototype.slice.call(track.children);
    var prev = $('[data-car-prev]', car), next = $('[data-car-next]', car), dotsEl = $('.car__dots', car);
    function step() { return items.length > 1 ? items[1].offsetLeft - items[0].offsetLeft : track.clientWidth; }
    function perView() { return Math.max(1, Math.round(track.clientWidth / step())); }
    function pages() { return Math.max(1, items.length - perView() + 1); }
    function cur() { return Math.round(track.scrollLeft / step()); }
    function buildDots() {
      if (!dotsEl) return;
      dotsEl.innerHTML = '';
      var n = pages();
      for (var k = 0; k < n; k++) {
        var b = document.createElement('button'); b.type = 'button';
        b.setAttribute('aria-label', 'Go to slide ' + (k + 1));
        (function (k) { on(b, 'click', function () { track.scrollTo({ left: k * step(), behavior: reduce ? 'auto' : 'smooth' }); }); })(k);
        dotsEl.appendChild(b);
      }
      update();
    }
    function update() {
      var c = cur(), n = pages();
      if (prev) prev.disabled = c <= 0;
      if (next) next.disabled = c >= n - 1;
      if (dotsEl) $$('button', dotsEl).forEach(function (b, k) { b.setAttribute('aria-current', k === Math.min(c, n - 1) ? 'true' : 'false'); });
    }
    on(prev, 'click', function () { track.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    on(next, 'click', function () { track.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
    var st; on(track, 'scroll', function () { clearTimeout(st); st = setTimeout(update, 60); }, { passive: true });
    var rt; on(window, 'resize', function () { clearTimeout(rt); rt = setTimeout(buildDots, 150); });
    buildDots();
  });

  /* ---------- Reveal on scroll + counters ---------- */
  var revealEls = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    // Clipped elements (.img-reveal) never intersect, so watch their parent instead.
    var targets = new Map();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        (targets.get(en.target) || []).forEach(function (t) { t.classList.add('is-in'); });
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) {
      var watch = el.classList.contains('img-reveal') ? el.parentElement : el;
      if (!targets.has(watch)) targets.set(watch, []);
      targets.get(watch).push(el);
      io.observe(watch);
    });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }
  var counters = $$('[data-count]');
  function runCount(el) {
    var to = +el.getAttribute('data-count'), from = +(el.getAttribute('data-from') || 0), t0 = null, dur = 1800;
    function f(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      el.textContent = Math.round(from + (to - from) * e);
      if (p < 1) requestAnimationFrame(f);
    }
    requestAnimationFrame(f);
  }
  if ('IntersectionObserver' in window && !reduce) {
    var co2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); co2.unobserve(en.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { co2.observe(c); });
  }

  /* ---------- Modal helpers ---------- */
  var lastFocus = null;
  function openModal(m) { lastFocus = document.activeElement; m.hidden = false; void m.offsetWidth; m.classList.add('is-open'); body.classList.add('no-scroll'); var c = $('[data-modal-close]', m); c && c.focus(); }
  function closeModal(m, after) {
    m.classList.remove('is-open'); body.classList.remove('no-scroll');
    setTimeout(function () { m.hidden = true; if (after) after(); }, 400);
    if (lastFocus) lastFocus.focus();
  }

  /* ---------- Video modal ---------- */
  var vm = $('#vmodal');
  if (vm) {
    var frame = $('.modal__frame', vm);
    $$('[data-video]').forEach(function (b) {
      on(b, 'click', function (e) {
        e.preventDefault();
        var id = b.getAttribute('data-video');
        frame.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0&modestbranding=1" title="Forest Hills at Tala video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
        openModal(vm);
      });
    });
    function closeV() { closeModal(vm, function () { frame.innerHTML = ''; }); }
    on($('[data-modal-close]', vm), 'click', closeV);
    on(vm, 'click', function (e) { if (e.target === vm) closeV(); });
    on(document, 'keydown', function (e) { if (e.key === 'Escape' && vm.classList.contains('is-open')) closeV(); });
  }

  /* ---------- Lightbox ---------- */
  var lb = $('#lightbox');
  if (lb) {
    var lbImg = $('img', lb), lbCap = $('figcaption', lb), lbCount = $('.lb__count', lb);
    var group = [], gi = 0;
    function show(n) {
      gi = (n + group.length) % group.length;
      var it = group[gi];
      lbImg.src = it.getAttribute('data-full');
      lbImg.alt = it.getAttribute('data-alt') || '';
      lbCap.textContent = it.getAttribute('data-alt') || '';
      lbCount.textContent = pad(gi + 1) + ' / ' + pad(group.length);
    }
    $$('[data-lb]').forEach(function (it) {
      on(it, 'click', function () {
        var g = it.getAttribute('data-lb');
        group = $$('[data-lb="' + g + '"]').filter(function (x) { return !x.hidden; });
        show(group.indexOf(it));
        openModal(lb);
      });
    });
    function closeL() { closeModal(lb); }
    on($('[data-modal-close]', lb), 'click', closeL);
    on($('.lb__prev', lb), 'click', function () { show(gi - 1); });
    on($('.lb__next', lb), 'click', function () { show(gi + 1); });
    on(lb, 'click', function (e) { if (e.target === lb) closeL(); });
    on(document, 'keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') closeL();
      if (e.key === 'ArrowLeft') show(gi - 1);
      if (e.key === 'ArrowRight') show(gi + 1);
    });
  }

  /* ---------- Filters (stays + gallery) ---------- */
  $$('[data-filter-group]').forEach(function (grp) {
    var target = document.getElementById(grp.getAttribute('data-filter-group'));
    var chips = $$('[data-filter]', grp);
    function apply(val) {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-filter') === val ? 'true' : 'false'); });
      Array.prototype.slice.call(target.children).forEach(function (el) {
        var cats = (el.getAttribute('data-cat') || '').split(' ');
        el.hidden = !(val === 'all' || cats.indexOf(val) > -1);
      });
    }
    chips.forEach(function (c) { on(c, 'click', function () { apply(c.getAttribute('data-filter')); }); });
    function fromHash(scroll) {
      var h = (location.hash || '').replace('#', '');
      if (!h || !chips.some(function (c) { return c.getAttribute('data-filter') === h; })) return;
      apply(h);
      if (scroll) {
        var y = grp.getBoundingClientRect().top + window.pageYOffset - 140;
        window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
      }
    }
    fromHash(true);
    on(window, 'hashchange', function () { fromHash(true); });
  });

  /* ---------- Enquiry forms → WhatsApp / email ---------- */
  $$('[data-enquiry]').forEach(function (form) {
    var note = $('.form__note', form);
    var dt = $('input[type="date"]', form);
    if (dt) dt.min = isoDate(new Date());
    $$('input[type="date"]', form).forEach(function (d) { d.min = isoDate(new Date()); });
    function compose() {
      var lines = ['Hello Forest Hills, I have an enquiry.'];
      $$('[name]', form).forEach(function (f) {
        if (!f.value || f.type === 'submit') return;
        var lab = f.getAttribute('data-label') || f.name;
        var v = f.type === 'date' ? fmtDate(f.value) : f.value;
        lines.push(lab + ': ' + v);
      });
      return lines.join('\n');
    }
    function valid() {
      var bad = $$('[required]', form).filter(function (f) { return !f.value.trim(); });
      if (bad.length) {
        if (note) { note.textContent = 'Please add your ' + (bad[0].getAttribute('data-label') || bad[0].name).toLowerCase() + '.'; note.classList.add('is-err'); }
        bad[0].focus();
        return false;
      }
      if (note) note.classList.remove('is-err');
      return true;
    }
    /* forms with data-thanks move on to the thank-you page once the message is opened */
    function thanks() {
      var to = form.getAttribute('data-thanks');
      if (to) setTimeout(function () { window.location.href = to; }, 1500);
    }
    on(form, 'submit', function (e) {
      track('enquiry_submit', { form: form.closest('section, aside, .drawer') ? (form.closest('section, aside, .drawer').id || 'form') : 'form' });
      e.preventDefault();
      if (!valid()) return;
      window.open(waLink(compose()), '_blank', 'noopener');
      if (note) note.textContent = 'Opening WhatsApp with your details. You can also call +91 98192 02000.';
      thanks();
    });
    on($('[data-enquiry-mail]', form), 'click', function () {
      if (!valid()) return;
      var subj = 'Enquiry from the website';
      location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(compose());
      thanks();
    });
  });

  /* ---------- Enquiry drawer ---------- */
  var drawer = $('#drawer');
  if (drawer) {
    function setDrawer(open) {
      if (open) lastFocus = document.activeElement;
      drawer.classList.toggle('is-open', open);
      drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
      body.classList.toggle('no-scroll', open);
      if (open) { var f = $('input, select, textarea', drawer); setTimeout(function () { f && f.focus(); }, 350); }
      else if (lastFocus) lastFocus.focus();
    }
    $$('[data-drawer-open]').forEach(function (b) {
      on(b, 'click', function (e) {
        e.preventDefault(); setDrawer(true);
        var pre = b.getAttribute('data-stay'), sel = $('select[name="stay"]', drawer);
        if (pre && sel) sel.value = pre;
      });
    });
    $$('[data-drawer-close]', drawer).forEach(function (b) { on(b, 'click', function () { setDrawer(false); }); });
    on(document, 'keydown', function (e) { if (e.key === 'Escape' && drawer.classList.contains('is-open')) setDrawer(false); });
  }

  /* ---------- Back to top ---------- */
  on($('.totop'), 'click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* ---------- Year ---------- */
  $$('[data-year]').forEach(function (y) { y.textContent = new Date().getFullYear(); });
})();
