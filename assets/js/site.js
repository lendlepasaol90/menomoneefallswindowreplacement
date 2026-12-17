/* Menomonee Falls Window Replacement — interactions (no dependencies) */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  root.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var CFG = window.MFWR_CONFIG || {};
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }

  /* ---------- header ---------- */
  var hdr = $('.hdr'), nav = $('.nav'), burger = $('.burger');
  function setHdrBottom() { if (hdr) root.style.setProperty('--hdr-b', hdr.getBoundingClientRect().bottom + 'px'); }
  if (hdr) {
    window.addEventListener('scroll', function () { hdr.classList.toggle('is-stuck', window.scrollY > 40); }, { passive: true });
  }
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = !nav.classList.contains('is-open');
      setHdrBottom();
      nav.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', String(open));
      d.body.style.overflow = open ? 'hidden' : '';
    });
  }
  $$('.has-sub > button').forEach(function (btn) {
    var li = btn.parentNode;
    btn.addEventListener('click', function () {
      var open = !li.classList.contains('is-open');
      $$('.has-sub.is-open').forEach(function (o) { o.classList.remove('is-open'); $('button', o).setAttribute('aria-expanded', 'false'); });
      li.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  d.addEventListener('click', function (e) {
    if (!e.target.closest('.has-sub')) $$('.has-sub.is-open').forEach(function (o) { o.classList.remove('is-open'); $('button', o).setAttribute('aria-expanded', 'false'); });
  });

  /* ---------- reveal on scroll ---------- */
  var rev = $$('[data-r]');
  if (reduce || !('IntersectionObserver' in window)) {
    rev.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach(function (el) { io.observe(el); });
  }

  /* ---------- subtle parallax (desktop only) ---------- */
  var bands = $$('.band-img');
  if (bands.length && !reduce && window.matchMedia('(min-width: 900px)').matches) {
    var ticking = false;
    var par = function () {
      bands.forEach(function (m) {
        var r = m.parentNode.getBoundingClientRect();
        if (r.bottom < 0 || r.top > window.innerHeight) return;
        var p = (r.top + r.height / 2 - window.innerHeight / 2) / window.innerHeight;
        m.style.transform = 'translate3d(0,' + (p * -42).toFixed(1) + 'px,0)';
      });
      ticking = false;
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(par); } }, { passive: true });
    par();
  }

  /* ---------- style explorer (hover/focus preview) ---------- */
  $$('[data-explorer]').forEach(function (box) {
    var view = $('.ex-view', box); if (!view) return;
    var vImg = $('img', view), vH = $('h3', view), vP = $('p', view), vA = $('a.more', view);
    var links = $$('.ex-list a', box);
    function show(a) {
      links.forEach(function (l) { l.classList.toggle('is-on', l === a); });
      vImg.style.opacity = 0;
      setTimeout(function () {
        vImg.src = a.getAttribute('data-img'); vImg.srcset = a.getAttribute('data-srcset'); vImg.alt = a.getAttribute('data-alt');
        vImg.style.opacity = 1;
      }, reduce ? 0 : 160);
      vH.textContent = a.getAttribute('data-title'); vP.textContent = a.getAttribute('data-desc');
      vA.href = a.getAttribute('href'); vA.firstChild.textContent = 'Read about ' + a.getAttribute('data-title').toLowerCase() + ' ';
    }
    links.forEach(function (a) {
      a.addEventListener('mouseenter', function () { show(a); });
      a.addEventListener('focus', function () { show(a); });
    });
  });

  /* ---------- table of contents highlight ---------- */
  var tocLinks = $$('.toc a[href^="#"]');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var tio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { tocLinks.forEach(function (a) { a.classList.remove('is-on'); }); if (map[e.target.id]) map[e.target.id].classList.add('is-on'); }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { var el = d.getElementById(id); if (el) tio.observe(el); });
  }

  /* ---------- estimate sheet ---------- */
  var drawer = $('#estimate'), lastFocus = null;
  function openDrawer(prefill) {
    if (!drawer) return;
    lastFocus = d.activeElement;
    if (nav && nav.classList.contains('is-open')) burger.click();
    drawer.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
    d.body.style.overflow = 'hidden';
    var f = $('form', drawer);
    if (prefill) Object.keys(prefill).forEach(function (k) { if (f.elements[k] && prefill[k]) f.elements[k].value = prefill[k]; });
    setTimeout(function () { var first = $('input:not([tabindex="-1"])', f); if (first) first.focus(); }, 60);
  }
  function closeDrawer() {
    if (!drawer || !drawer.classList.contains('is-open')) return;
    drawer.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
    d.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  }
  d.addEventListener('click', function (e) {
    var o = e.target.closest('[data-estimate]');
    if (o) { e.preventDefault(); openDrawer(); }
    if (e.target.closest('[data-close]')) closeDrawer();
  });
  if (drawer) drawer.addEventListener('keydown', function (e) {
    if (e.key !== 'Tab') return;
    var f = $$('button,input,select,textarea,a[href]', drawer).filter(function (el) { return el.tabIndex !== -1 && el.offsetParent !== null; });
    if (!f.length) return;
    if (e.shiftKey && d.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && d.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  });

  /* ---------- forms ---------- */
  var RULES = {
    name: function (v) { return v.trim().length >= 2; },
    email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); },
    phone: function (v) { return v.replace(/\D/g, '').length >= 10; },
    zip: function (v) { return /^\d{5}(-\d{4})?$/.test(v.trim()); },
    windows: function (v) { return v === '' || (/^\d+$/.test(v) && +v >= 1 && +v <= 200); }
  };
  function check(el) {
    var rule = RULES[el.name], ok = true;
    if (el.required && !el.value.trim()) ok = false;
    else if (rule && el.value.trim() && !rule(el.value)) ok = false;
    el.setAttribute('aria-invalid', String(!ok));
    return ok;
  }
  function msg(form, kind, text) {
    var m = $('.form-msg', form);
    m.className = 'form-msg ' + (kind === 'ok' ? 'is-ok' : 'is-err');
    m.textContent = text;
    m.focus();
  }
  $$('form[data-lead]').forEach(function (form) {
    var started = Date.now();
    $$('input,select,textarea', form).forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value || el.getAttribute('aria-invalid') === 'true') check(el); });
      el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') check(el); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fields = $$('input:not([type=radio]):not(.trap-field),select,textarea', form);
      var bad = fields.filter(function (el) { return !check(el); });
      if (bad.length) { bad[0].focus(); return; }

      /* quick form in the hero hands off to the full estimate panel */
      if (form.hasAttribute('data-quick')) {
        var pre = {};
        fields.forEach(function (el) { pre[el.name] = el.value; });
        openDrawer(pre);
        return;
      }
      /* spam traps: honeypot + minimum fill time */
      if (form.elements.company && form.elements.company.value) return;
      if (Date.now() - started < 2500) { msg(form, 'err', 'That was quick. Please review your details and submit again.'); started = 0; return; }

      var endpoint = (CFG.formEndpoint || '').trim();
      if (!endpoint) {
        msg(form, 'err', 'Online requests are not switched on yet, so this form has not been sent. Please call ' + (CFG.phone || 'us') + ' to request your estimate.');
        return;
      }
      var btn = $('button[type=submit]', form), label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Sending…';
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k !== 'company') data[k] = v; });
      data.page = location.pathname;
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); })
        .then(function () { form.reset(); msg(form, 'ok', 'Thank you. Your estimate request has been received and we will contact you using your preferred method.'); })
        .catch(function () { msg(form, 'err', 'Sorry, your request could not be sent. Please try again or call ' + (CFG.phone || 'us') + '.'); })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });

  /* ---------- gallery filter + lightbox ---------- */
  var gal = $('.masonry');
  if (gal) {
    var figs = $$('figure', gal), lb = $('.lb'), lbImg = $('img', lb), lbCap = $('p', lb), cur = 0, visible = figs, opener = null;
    $$('.filters button').forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.filters button').forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        var c = b.getAttribute('data-cat');
        figs.forEach(function (f) { f.classList.toggle('is-hidden', c !== 'all' && f.getAttribute('data-cat') !== c); });
        visible = figs.filter(function (f) { return !f.classList.contains('is-hidden'); });
        $('.gal-count').textContent = visible.length + ' image' + (visible.length === 1 ? '' : 's');
      });
    });
    var show = function (i) {
      cur = (i + visible.length) % visible.length;
      var f = visible[cur], im = $('img', f);
      lbImg.src = $('button', f).getAttribute('data-full');
      lbImg.alt = im.alt;
      lbCap.textContent = $('figcaption', f).textContent.trim().replace(/\s+/g, ' ');
    };
    figs.forEach(function (f) {
      $('button', f).addEventListener('click', function () {
        opener = this; show(visible.indexOf(f));
        lb.classList.add('is-open'); lb.setAttribute('aria-hidden', 'false'); d.body.style.overflow = 'hidden';
        $('.lb-x', lb).focus();
      });
    });
    var closeLb = function () { lb.classList.remove('is-open'); lb.setAttribute('aria-hidden', 'true'); d.body.style.overflow = ''; lbImg.src = ''; if (opener) opener.focus(); };
    $('.lb-x', lb).addEventListener('click', closeLb);
    $('.lb-p', lb).addEventListener('click', function () { show(cur - 1); });
    $('.lb-n', lb).addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    d.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') closeLb();
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
      if (e.key === 'Tab') {
        var b = $$('button', lb), i = b.indexOf(d.activeElement);
        e.preventDefault(); b[(i + (e.shiftKey ? -1 : 1) + b.length) % b.length].focus();
      }
    });
  }

  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDrawer(); });
  var y = $('[data-year]'); if (y) y.textContent = new Date().getFullYear();
})();
