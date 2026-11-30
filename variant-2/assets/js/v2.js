/* Вариант 2: поведение шапки текущего сайта (мобильное меню) и анимации появления блоков. */
(() => {
  /* Мобильное меню (на текущем сайте — Bootstrap collapse) */
  document.querySelectorAll('.navbar-toggler[data-target]').forEach((btn) => {
    const target = document.querySelector(btn.getAttribute('data-target'));
    const burger = btn.querySelector('.hamburger');
    if (!target) return;
    btn.addEventListener('click', () => {
      const open = !target.classList.contains('show');
      target.classList.toggle('show', open);
      burger?.classList.toggle('is-active', open);
      btn.setAttribute('aria-expanded', String(open));
    });
    target.addEventListener('click', (e) => {
      if (e.target.closest('a')) { target.classList.remove('show'); burger?.classList.remove('is-active'); btn.setAttribute('aria-expanded', 'false'); }
    });
  });

  /* Высота «плавающей» шапки — для отступа внутренних страниц */
  const header = document.querySelector('#b1167 header');
  const setHeaderH = () => { if (header) document.documentElement.style.setProperty('--v2-header-h', header.offsetHeight + 'px'); };
  setHeaderH();
  window.addEventListener('resize', setHeaderH);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(setHeaderH);

  /* Фильтры каталога на мобильном: тот же переключатель, что в варианте 1 */
  const filters = document.querySelector('[data-filters]');
  if (filters) filters.id = filters.id || 'v2-filters';

  /* Анимации появления: классы animate.css (fadeInRight, fadeInUp, slideInUp), как на текущем сайте */
  const items = Array.from(document.querySelectorAll('.js-animation'));
  if (!items.length || matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      io.unobserve(el);
      el.classList.remove('v2-anim-wait');
      el.classList.add('animated');
    });
  }, { threshold: 0.15 });
  items.forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.top < innerHeight) { el.classList.add('animated'); return; }
    el.classList.add('v2-anim-wait');
    io.observe(el);
  });
})();
