/* НПП «Контур+» — демо-макет. Общие сценарии для всех страниц. */
(() => {
  const doc = document.documentElement;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- Блокировка прокрутки (меню и диалог) ---------- */
  const locks = new Set();
  function lock(reason, on) {
    if (on) locks.add(reason); else locks.delete(reason);
    doc.classList.toggle('is-locked', locks.size > 0);
  }

  /* ---------- Шапка ---------- */
  const header = $('[data-header]');
  let lastY = window.scrollY;
  function onScroll() {
    const y = window.scrollY;
    if (header) {
      header.classList.toggle('is-solid', y > 24 || locks.has('menu'));
      const delta = y - lastY;
      if (locks.size === 0 && y > 520 && delta > 6) header.classList.add('is-hidden');
      else if (delta < -6 || y < 520) header.classList.remove('is-hidden');
    }
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  // Шапка возвращается, когда фокус уходит в навигацию с клавиатуры
  header?.addEventListener('focusin', () => header.classList.remove('is-hidden'));

  /* ---------- Мобильное меню ---------- */
  const burger = $('[data-burger]');
  const menu = $('[data-mobile-menu]');
  function setMenu(open) {
    if (!burger || !menu) return;
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    menu.classList.toggle('is-open', open);
    menu.inert = !open;
    lock('menu', open);
    header?.classList.remove('is-hidden');
    onScroll();
  }
  if (menu) menu.inert = true;
  burger?.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  menu?.addEventListener('click', (e) => { if (e.target.closest('a[href], [data-section], [data-enquiry]')) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && locks.has('menu') && !dialog?.open) { setMenu(false); burger?.focus(); }
  });
  matchMedia('(min-width: 1101px)').addEventListener('change', (e) => { if (e.matches) setMenu(false); });

  /* ---------- Появление при прокрутке ---------- */
  const revealTargets = $$('[data-reveal], [data-observe], .contour');
  if ('IntersectionObserver' in window && !reduceMotion.matches) {
    const io = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add('is-in');
        io.unobserve(entry.target);
      }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    revealTargets.forEach((el) => io.observe(el));
  } else {
    revealTargets.forEach((el) => el.classList.add('is-in'));
  }

  /* ---------- Диалог: раздел вне демо / заявка / карточка товара ---------- */
  const dialog = $('[data-dialog]');
  let opener = null;

  function clearForm(form) {
    if (!form) return;
    form.reset();
    form.hidden = false;
    delete form.dataset.touched;
    $$('.is-invalid', form).forEach((el) => el.classList.remove('is-invalid'));
    $$('[data-error], [data-error-consent]', form).forEach((el) => { el.textContent = ''; });
    $$('[aria-invalid]', form).forEach((el) => el.removeAttribute('aria-invalid'));
    $$('[data-dropzone]', form).forEach(resetDropzone);
    const success = form.parentElement.querySelector('[data-success]');
    if (success) success.hidden = true;
  }

  function showPanel(name) {
    let title = null;
    $$('[data-panel]', dialog).forEach((panel) => {
      const active = panel.dataset.panel === name;
      panel.hidden = !active;
      if (active) title = panel.querySelector('h2[id], h3[id]');
    });
    dialog.classList.toggle('dialog--wide', name === 'product');
    if (title) dialog.setAttribute('aria-labelledby', title.id);
    $$('.dialog-scroll', dialog).forEach((s) => { s.scrollTop = 0; });
    return title;
  }

  function openDialog(name, trigger, setup) {
    if (!dialog) return;
    if (!dialog.open) $$('[data-form]', dialog).forEach(clearForm);
    if (setup) setup(dialog);
    const title = showPanel(name);
    if (!dialog.open) {
      opener = trigger || document.activeElement;
      dialog.classList.remove('is-closing');
      dialog.showModal();
      lock('dialog', true);
    }
    title?.focus({ preventScroll: true });
  }

  function closeDialog() {
    if (!dialog || !dialog.open || dialog.classList.contains('is-closing')) return;
    if (reduceMotion.matches) { dialog.close(); return; }
    dialog.classList.add('is-closing');
    let done = false;
    const finish = () => { if (done) return; done = true; dialog.classList.remove('is-closing'); dialog.close(); };
    dialog.addEventListener('animationend', finish, { once: true });
    setTimeout(finish, 260);
  }

  function setEnquiry({ heading, item, label, img, back } = {}) {
    const title = $('[data-enquiry-title]', dialog);
    const ctx = $('[data-context]', dialog);
    title.textContent = heading || 'Оставить заявку';
    const hasItem = Boolean(item && item.trim());
    ctx.hidden = !hasItem;
    $('[data-context-name]', dialog).textContent = hasItem ? item.trim() : '';
    $('[data-context-label]', dialog).textContent = label || 'Вы выбрали';
    const image = $('[data-context-img]', dialog);
    if (img) { image.src = img; image.hidden = false; } else { image.removeAttribute('src'); image.hidden = true; }
    const backBtn = $('[data-back-product]', dialog);
    if (backBtn) backBtn.hidden = !back;
    const form = $('[data-panel="enquiry"] [data-form]', dialog);
    clearForm(form);
  }

  function openEnquiry(opts, trigger) {
    openDialog('enquiry', trigger, () => setEnquiry(opts));
  }

  function openSection(name, trigger) {
    openDialog('section', trigger, () => {
      $('[data-section-title]', dialog).textContent = name;
      $('[data-section-name]', dialog).textContent = '«' + name + '»';
      dialog.dataset.section = name;
    });
  }

  if (dialog) {
    dialog.addEventListener('cancel', (e) => { e.preventDefault(); closeDialog(); });
    dialog.addEventListener('close', () => {
      lock('dialog', false);
      $$('[data-form]', dialog).forEach(clearForm);
      if (opener && opener.isConnected) opener.focus({ preventScroll: true });
      opener = null;
    });
    dialog.addEventListener('click', (e) => {
      if (e.target.closest('[data-close]')) { closeDialog(); return; }
      if (e.target === dialog) {
        const r = dialog.getBoundingClientRect();
        const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
        if (!inside) closeDialog();
      }
      if (e.target.closest('[data-to-enquiry]')) {
        const name = dialog.dataset.section || '';
        openEnquiry({ heading: 'Оставить заявку', item: name, label: 'По разделу' });
      }
    });
    // Фокус не уходит за пределы окна
    dialog.addEventListener('keydown', (e) => {
      if (e.key !== 'Tab') return;
      const focusables = $$('button:not(:disabled), a[href], input:not(:disabled), select:not(:disabled), textarea:not(:disabled), [tabindex]:not([tabindex="-1"])', dialog)
        .filter((el) => el.getClientRects().length && !el.closest('[hidden]'));
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      const active = document.activeElement;
      const known = focusables.includes(active);
      if (e.shiftKey && (active === first || !known)) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && (active === last || !known)) { e.preventDefault(); first.focus(); }
    });
  }

  // Делегирование кликов: разделы вне демо и заявки
  document.addEventListener('click', (e) => {
    const section = e.target.closest('[data-section]');
    if (section && !section.closest('[data-dialog]')) {
      e.preventDefault();
      openSection(section.dataset.section || section.textContent.trim(), section);
      return;
    }
    const enquiry = e.target.closest('[data-enquiry]');
    if (enquiry) {
      e.preventDefault();
      openEnquiry({
        heading: enquiry.dataset.heading,
        item: enquiry.dataset.enquiry,
        img: enquiry.dataset.img,
        label: enquiry.dataset.label,
      }, enquiry);
    }
  });

  /* ---------- Формы (только локально, без отправки) ---------- */
  function formatPhone(value) {
    let d = value.replace(/\D/g, '');
    if (!d) return '';
    if (d[0] === '8') d = '7' + d.slice(1);
    if (d[0] !== '7') d = '7' + d;
    d = d.slice(0, 11);
    let out = '+7';
    if (d.length > 1) out += ' (' + d.slice(1, 4);
    if (d.length >= 4) out += ')';
    if (d.length > 4) out += ' ' + d.slice(4, 7);
    if (d.length > 7) out += '-' + d.slice(7, 9);
    if (d.length > 9) out += '-' + d.slice(9, 11);
    return out;
  }

  function setFieldError(input, message) {
    const field = input.closest('.field');
    const err = field && field.querySelector('[data-error]');
    field?.classList.toggle('is-invalid', Boolean(message));
    if (err) {
      err.id = err.id || input.id + '-error';
      err.textContent = message || '';
      input.setAttribute('aria-describedby', err.id);
    }
    if (message) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
  }

  function validate(form, focusFirst) {
    const problems = [];
    const { name, phone, email, consent } = form.elements;
    if (name) {
      const msg = name.value.trim().length < 2 ? 'Укажите имя' : '';
      setFieldError(name, msg); if (msg) problems.push(name);
    }
    if (phone) {
      const digits = phone.value.replace(/\D/g, '');
      const msg = !digits ? 'Укажите телефон' : digits.length < 11 ? 'Введите номер полностью: 11 цифр' : '';
      setFieldError(phone, msg); if (msg) problems.push(phone);
    }
    if (email) {
      const v = email.value.trim();
      const msg = v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? 'Проверьте адрес: пример name@company.ru' : '';
      setFieldError(email, msg); if (msg) problems.push(email);
    }
    if (consent) {
      const box = consent.closest('.check');
      const err = form.querySelector('[data-error-consent]');
      const ok = consent.checked;
      box.classList.toggle('is-invalid', !ok);
      if (err) { err.id = err.id || 'consent-err-' + Math.random().toString(36).slice(2, 7); err.textContent = ok ? '' : 'Нужно согласие на обработку данных'; consent.setAttribute('aria-describedby', err.id); }
      if (!ok) problems.push(consent);
    }
    if (focusFirst && problems[0]) problems[0].focus();
    return problems.length === 0;
  }

  function resetDropzone(zone) {
    zone.classList.remove('has-file');
    const label = zone.querySelector('[data-file-name]');
    if (label) label.textContent = 'Прикрепить чертёж или фото';
  }

  $$('[data-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      form.dataset.touched = 'true';
      if (!validate(form, true)) return;
      const success = form.parentElement.querySelector('[data-success]');
      form.reset();
      $$('[data-dropzone]', form).forEach(resetDropzone);
      form.hidden = true;
      if (success) { success.hidden = false; success.focus({ preventScroll: true }); }
    });
    form.addEventListener('input', (e) => {
      if (e.target.matches('[data-phone]') && !(e.inputType || '').startsWith('delete')) {
        e.target.value = formatPhone(e.target.value);
      }
      if (form.dataset.touched) validate(form, false);
    });
    form.addEventListener('change', () => { if (form.dataset.touched) validate(form, false); });
    $$('[data-phone]', form).forEach((input) => {
      input.addEventListener('focus', () => { if (!input.value) input.value = '+7 ('; });
      input.addEventListener('blur', () => { if (input.value.replace(/\D/g, '').length <= 1) input.value = ''; else input.value = formatPhone(input.value); });
    });
    $$('[data-dropzone]', form).forEach((zone) => {
      const input = zone.querySelector('input[type="file"]');
      input.addEventListener('change', () => {
        const file = input.files && input.files[0];
        zone.classList.toggle('has-file', Boolean(file));
        zone.querySelector('[data-file-name]').textContent = file ? file.name : 'Прикрепить чертёж или фото';
      });
    });
  });

  $$('[data-form-again]').forEach((btn) => btn.addEventListener('click', () => {
    const card = btn.closest('.form-card');
    const form = $('[data-form]', card);
    clearForm(form);
    $('input', form)?.focus();
  }));

  /* ---------- FAQ ---------- */
  $$('[data-faq] .faq-q').forEach((btn) => {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', String(open));
      btn.closest('.faq-item').classList.toggle('is-open', open);
    });
  });

  /* ---------- До / после ---------- */
  $$('[data-ba]').forEach((ba) => {
    const buttons = $$('[data-ba-set]', ba);
    const thumb = $('.seg-thumb', ba);
    const label = $('[data-ba-label]', ba);
    function moveThumb() {
      const active = buttons.find((b) => b.getAttribute('aria-pressed') === 'true');
      if (!active || !thumb) return;
      thumb.style.width = active.offsetWidth + 'px';
      thumb.style.transform = 'translateX(' + (active.offsetLeft - 3) + 'px)';
    }
    function set(state) {
      ba.dataset.state = state;
      buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.baSet === state)));
      label.textContent = state === 'after' ? 'После' : 'До';
      moveThumb();
    }
    buttons.forEach((b) => b.addEventListener('click', () => { ba.dataset.auto = 'off'; set(b.dataset.baSet); }));
    window.addEventListener('resize', moveThumb);
    set('before');
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(([entry]) => {
        if (!entry.isIntersecting) return;
        io.disconnect();
        setTimeout(() => { if (ba.dataset.auto !== 'off') set('after'); }, 1100);
      }, { threshold: 0.55 });
      io.observe(ba);
    }
  });

  /* ---------- Лента оборудования ---------- */
  const scroller = $('[data-eq]');
  if (scroller) {
    const prev = $('[data-eq-prev]');
    const next = $('[data-eq-next]');
    const bar = $('[data-eq-progress]');
    const step = () => { const card = $('.eq-card', scroller); return card ? card.offsetWidth + 10 : 300; };
    const behavior = () => (reduceMotion.matches ? 'auto' : 'smooth');
    prev?.addEventListener('click', () => scroller.scrollBy({ left: -step(), behavior: behavior() }));
    next?.addEventListener('click', () => scroller.scrollBy({ left: step(), behavior: behavior() }));
    function update() {
      const max = scroller.scrollWidth - scroller.clientWidth;
      const visible = Math.min(1, scroller.clientWidth / scroller.scrollWidth);
      const p = max > 0 ? scroller.scrollLeft / max : 0;
      if (bar) {
        bar.style.width = visible * 100 + '%';
        bar.style.transform = 'translateX(' + p * (1 / visible - 1) * 100 + '%)';
      }
      if (prev) prev.disabled = scroller.scrollLeft < 4;
      if (next) next.disabled = scroller.scrollLeft > max - 4;
    }
    scroller.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();

    // Перетаскивание мышью
    let drag = null;
    scroller.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      drag = { x: e.clientX, left: scroller.scrollLeft, moved: false };
    });
    window.addEventListener('pointermove', (e) => {
      if (!drag) return;
      const dx = e.clientX - drag.x;
      if (!drag.moved && Math.abs(dx) > 5) { drag.moved = true; scroller.style.scrollSnapType = 'none'; scroller.style.cursor = 'grabbing'; }
      if (drag.moved) scroller.scrollLeft = drag.left - dx;
    });
    window.addEventListener('pointerup', () => {
      if (!drag) return;
      const moved = drag.moved;
      drag = null;
      scroller.style.cursor = '';
      if (moved) {
        const swallow = (ev) => { ev.stopPropagation(); ev.preventDefault(); };
        scroller.addEventListener('click', swallow, { capture: true, once: true });
        setTimeout(() => scroller.removeEventListener('click', swallow, { capture: true }), 50);
        const s = scroller.scrollLeft;
        scroller.style.scrollSnapType = '';
        scroller.scrollLeft = s;
      }
    });
    scroller.addEventListener('dragstart', (e) => e.preventDefault());
  }

  /* ---------- Переключатель вариантов первого экрана (инструмент прототипа) ---------- */
  const stage = document.getElementById('hero-stage');
  const picker = $('.proto-picker');
  if (stage && picker) {
    const initial = stage.innerHTML;
    const variants = [
      () => initial,
      () => document.getElementById('hero-v2').innerHTML,
      () => document.getElementById('hero-v3').innerHTML,
    ];
    const highlight = picker.querySelector('.proto-picker-highlight');
    const items = $$('.proto-picker-item:not(.proto-picker-replay)', picker);
    const replay = picker.querySelector('.proto-picker-replay');
    let current = 0;

    const moveHighlight = () => {
      const el = items[current];
      highlight.style.width = el.offsetWidth + 'px';
      highlight.style.transform = 'translateX(' + el.offsetLeft + 'px)';
    };
    const mount = (i) => {
      stage.innerHTML = '';
      requestAnimationFrame(() => { stage.innerHTML = variants[i](); });
    };
    const setActive = (i, initialLoad) => {
      if (i < 0 || i >= variants.length) return;
      current = i;
      items.forEach((el, j) => {
        el.toggleAttribute('data-active', j === i);
        if (j === i) el.setAttribute('aria-current', 'true'); else el.removeAttribute('aria-current');
      });
      moveHighlight();
      const url = new URL(location.href);
      url.searchParams.set('v', i + 1);
      try { history.replaceState(null, '', url); } catch (err) { /* file:// в некоторых браузерах */ }
      if (!(initialLoad && i === 0)) mount(i);
    };

    items.forEach((el, i) => el.addEventListener('click', () => setActive(i)));
    replay?.addEventListener('click', () => mount(current));
    window.addEventListener('resize', moveHighlight);
    document.addEventListener('keydown', (e) => {
      const t = e.target;
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable) return;
      if (e.metaKey || e.ctrlKey || e.altKey || e.shiftKey) return;
      if (dialog?.open || locks.has('menu') || t.closest?.('[data-eq]')) return;
      const num = parseInt(e.key, 10);
      if (num >= 1 && num <= variants.length) setActive(num - 1);
      else if (e.key === 'ArrowRight') setActive((current + 1) % variants.length);
      else if (e.key === 'ArrowLeft') setActive((current - 1 + variants.length) % variants.length);
      else if (e.key === 'r' || e.key === 'R' || e.key === 'к' || e.key === 'К') mount(current);
    });

    const requested = parseInt(new URLSearchParams(location.search).get('v'), 10);
    setActive(requested >= 1 && requested <= variants.length ? requested - 1 : 0, true);
    requestAnimationFrame(() => requestAnimationFrame(() => picker.setAttribute('data-ready', '')));
  }

  /* ---------- Поиск по каталогу с первого экрана ---------- */
  document.addEventListener('submit', (e) => {
    const form = e.target.closest('[data-hero-search]');
    if (!form) return;
    e.preventDefault();
    const q = (form.querySelector('input[type="search"]').value || '').trim();
    location.href = 'catalog.html' + (q ? '?q=' + encodeURIComponent(q) : '');
  });

  /* ---------- Счётчики цифр («О компании») ---------- */
  const fmt = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  const counters = $$('[data-count-to]');
  if (counters.length && 'IntersectionObserver' in window && !reduceMotion.matches) {
    counters.forEach((el) => { el.textContent = '0'; });
    const countIo = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        countIo.unobserve(entry.target);
        const el = entry.target;
        const to = Number(el.dataset.countTo);
        const dur = 1600;
        const start = performance.now();
        const tick = (now) => {
          const t = Math.min(1, (now - start) / dur);
          const eased = 1 - Math.pow(1 - t, 4);
          el.textContent = fmt(to * eased);
          if (t < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.6 });
    counters.forEach((el) => countIo.observe(el));
  } else {
    counters.forEach((el) => { el.textContent = fmt(Number(el.dataset.countTo)); });
  }

  /* ---------- Страница изделия: галерея и количество ---------- */
  $$('[data-gallery]').forEach((gallery) => {
    const mainImg = $('[data-gallery-main]', gallery);
    const thumbs = $$('[data-gallery-src]', gallery);
    thumbs.forEach((btn) => btn.addEventListener('click', () => {
      mainImg.src = btn.dataset.gallerySrc;
      thumbs.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
    }));
  });

  $$('[data-order]').forEach((box) => {
    const input = $('[data-qty-input]', box);
    const orderBtn = $('.pd-order', box);
    const total = $('[data-total]', box);
    const note = $('[data-qty-note]');
    const max = Number(input.max) || 999;
    const price = Number(box.dataset.price);
    const from = box.dataset.from === '1';
    const unitName = box.dataset.unit || 'шт.';
    function update(raw, clampNow) {
      const wanted = parseInt(raw, 10);
      let q = wanted;
      if (!Number.isFinite(q) || q < 1) q = 1;
      if (q > max) q = max;
      if (clampNow) input.value = q;
      if (note) note.hidden = !(Number.isFinite(wanted) && wanted > max);
      const sum = (from ? 'от ' : '') + fmt(price * q) + ' ₽';
      total.textContent = sum;
      orderBtn.dataset.enquiry = box.dataset.name + ' · ' + box.dataset.sku + ' · ' + q + ' ' + unitName + ' · ' + sum;
    }
    $('[data-qty-dec]', box).addEventListener('click', () => update(Number(input.value) - 1, true));
    $('[data-qty-inc]', box).addEventListener('click', () => update(Number(input.value) + 1, true));
    input.addEventListener('input', () => update(input.value, false));
    input.addEventListener('change', () => update(input.value, true));
    update(input.value, true);
  });

  /* ---------- API для страницы каталога ---------- */
  window.Kontur = { openDialog, closeDialog, openEnquiry, openSection, showPanel };
})();
