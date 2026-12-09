// Shared behaviour: mobile menu, scroll reveals, tagline reveal.
(function () {
  var root = document.documentElement;

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  if (toggle) {
    var setOpen = function (open) {
      root.classList.toggle('menu-open', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    };
    toggle.addEventListener('click', function () { setOpen(!root.classList.contains('menu-open')); });
    document.querySelectorAll('.menu a').forEach(function (a) {
      a.addEventListener('click', function () { setOpen(false); });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
  }

  // Scroll reveals: each element rises once.
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Tagline reveal: words light up one at a time as each crosses the trigger line.
  var tag = document.querySelector('.tagline p');
  if (tag) {
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var words = tag.textContent.trim().split(/\s+/);
    tag.setAttribute('aria-label', words.join(' '));
    tag.textContent = '';
    words.forEach(function (w, i) {
      var s = document.createElement('span');
      s.className = 'w' + (reduce ? ' on' : '');
      s.setAttribute('aria-hidden', 'true');
      s.textContent = w;
      tag.appendChild(s);
      if (i < words.length - 1) tag.appendChild(document.createTextNode(' '));
    });
    if (!reduce) {
      var spans = tag.querySelectorAll('.w');
      var ticking = false;
      var update = function () {
        ticking = false;
        var r = tag.getBoundingClientRect();
        var vh = window.innerHeight;
        // Progress runs from 0 (block top at 85% of the viewport) to 1 (block bottom at 45%).
        var p = (vh * 0.85 - r.top) / (r.height + vh * 0.4);
        var n = Math.round(Math.max(0, Math.min(1, p)) * spans.length);
        spans.forEach(function (s, i) { if (i < n) s.classList.add('on'); });
      };
      window.addEventListener('scroll', function () {
        if (!ticking) { ticking = true; requestAnimationFrame(update); }
      }, { passive: true });
      update();
    }
  }
})();

// Background: the bright dot layer follows the cursor (mouse devices only).
(function () {
  var hot = document.querySelector('.bg-hot');
  if (!hot || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  var x = 0, y = 0, queued = false;
  window.addEventListener('pointermove', function (e) {
    x = e.clientX; y = e.clientY;
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () {
      queued = false;
      hot.style.setProperty('--mx', x + 'px');
      hot.style.setProperty('--my', y + 'px');
      hot.classList.add('on');
    });
  }, { passive: true });
  document.documentElement.addEventListener('pointerleave', function () { hot.classList.remove('on'); });
})();
