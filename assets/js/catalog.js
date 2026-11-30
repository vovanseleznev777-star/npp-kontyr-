/* НПП «Контур+» — каталог: фильтры, поиск, сортировка. Всё локально. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const dataEl = document.getElementById('catalog-data');
  const grid = $('[data-products]');
  if (!dataEl || !grid) return;

  const data = JSON.parse(dataEl.textContent);
  const cardById = Object.fromEntries($$('.product-card[data-id]', grid).map((c) => [c.dataset.id, c]));
  const ctaCard = $('[data-cta-card]', grid);
  const empty = $('[data-empty]');
  const countEl = $('[data-count]');
  const tabs = $$('[data-cat-tab]');
  const stockInput = $('input[name="stock"]');
  const appInputs = $$('input[name="app"]');
  const methodInputs = $$('input[name="method"]');
  const search = $('[data-search]');
  const searchClear = $('[data-search-clear]');
  const sortSelect = $('[data-sort]');
  const chips = $('[data-active-filters]');
  const filters = $('[data-filters]');
  const filtersToggle = $('[data-filters-toggle]');
  const filtersCount = $('[data-filters-count]');
  const baseTitle = document.title;

  const state = { cat: 'all', inStock: false, apps: new Set(), methods: new Set(), q: '', sort: 'default' };
  const norm = (s) => String(s).toLowerCase().replace(/ё/g, 'е').replace(/\s+/g, ' ').trim();
  const plural = (n, forms) => {
    const a = n % 10, b = n % 100;
    if (a === 1 && b !== 11) return forms[0];
    if (a >= 2 && a <= 4 && (b < 12 || b > 14)) return forms[1];
    return forms[2];
  };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  function filtered() {
    const q = norm(state.q);
    const list = data.products.filter((p) => {
      if (state.cat !== 'all' && p.cat !== state.cat) return false;
      if (state.inStock && !p.stock) return false;
      if (state.apps.size && !p.apps.some((a) => state.apps.has(a))) return false;
      if (state.methods.size && !p.methods.some((m) => state.methods.has(m))) return false;
      if (q) {
        const hay = norm([p.name, p.sku, data.cats[p.cat], p.material, ...(p.kw || [])].join(' '));
        if (!q.split(' ').every((word) => hay.includes(word))) return false;
      }
      return true;
    });
    if (state.sort === 'name') list.sort((a, b) => a.name.localeCompare(b.name, 'ru'));
    else if (state.sort === 'price-asc') list.sort((a, b) => a.price - b.price);
    else if (state.sort === 'price-desc') list.sort((a, b) => b.price - a.price);
    else list.sort((a, b) => a.order - b.order);
    return list;
  }

  function renderChips() {
    const items = [];
    if (state.cat !== 'all') items.push({ kind: 'cat', value: state.cat, label: data.cats[state.cat] });
    if (state.inStock) items.push({ kind: 'stock', value: 'in', label: 'В наличии' });
    state.apps.forEach((v) => items.push({ kind: 'app', value: v, label: data.apps[v] }));
    state.methods.forEach((v) => items.push({ kind: 'method', value: v, label: data.methods[v] }));
    if (state.q) items.push({ kind: 'q', value: state.q, label: '«' + state.q + '»' });
    chips.innerHTML = items.map((it) =>
      '<button type="button" data-chip-kind="' + it.kind + '" data-chip-value="' + esc(it.value) + '" aria-label="Убрать фильтр: ' + esc(it.label) + '">' +
      esc(it.label) + '<svg aria-hidden="true"><use href="#i-close"/></svg></button>').join('') +
      (items.length > 1 ? '<button type="button" class="reset-all" data-reset>Сбросить всё</button>' : '');
    const extra = state.apps.size + state.methods.size + (state.inStock ? 1 : 0);
    if (filtersCount) filtersCount.textContent = extra ? '(' + extra + ')' : '';
  }

  function syncControls() {
    tabs.forEach((t) => t.setAttribute('aria-pressed', String(t.dataset.catTab === state.cat)));
    if (stockInput) stockInput.checked = state.inStock;
    appInputs.forEach((i) => { i.checked = state.apps.has(i.value); });
    methodInputs.forEach((i) => { i.checked = state.methods.has(i.value); });
    if (search.value !== state.q) search.value = state.q;
    searchClear.hidden = !state.q;
    sortSelect.value = state.sort;
  }

  function syncUrl() {
    const url = new URL(location.href);
    url.searchParams.delete('cat'); url.searchParams.delete('q');
    if (state.cat !== 'all') url.searchParams.set('cat', state.cat);
    if (state.q) url.searchParams.set('q', state.q);
    try { history.replaceState(null, '', url); } catch (err) { /* file:// */ }
    document.title = state.cat !== 'all' ? data.cats[state.cat] + ' — каталог НПП «Контур+»' : baseTitle;
  }

  function apply(animate = true) {
    const list = filtered();
    const visible = new Set(list.map((p) => p.id));
    list.forEach((p, i) => {
      const card = cardById[p.id];
      card.hidden = false;
      card.style.setProperty('--i', String(Math.min(i, 8)));
      grid.insertBefore(card, ctaCard);
    });
    Object.values(cardById).forEach((card) => { if (!visible.has(card.dataset.id)) card.hidden = true; });
    if (ctaCard) ctaCard.hidden = list.length === 0;
    empty.hidden = list.length > 0;
    countEl.innerHTML = 'Найдено: <b>' + list.length + '</b> ' + plural(list.length, ['позиция', 'позиции', 'позиций']);
    syncControls();
    renderChips();
    syncUrl();
    if (animate) {
      grid.classList.remove('is-animating');
      void grid.offsetWidth;
      grid.classList.add('is-animating');
      clearTimeout(apply.t);
      apply.t = setTimeout(() => grid.classList.remove('is-animating'), 900);
    }
  }

  function reset() {
    state.cat = 'all'; state.inStock = false; state.apps.clear(); state.methods.clear(); state.q = ''; state.sort = 'default';
    apply();
  }

  /* ---------- Управление ---------- */
  tabs.forEach((t) => t.addEventListener('click', () => { state.cat = t.dataset.catTab; apply(); }));
  stockInput?.addEventListener('change', () => { state.inStock = stockInput.checked; apply(); });
  appInputs.forEach((i) => i.addEventListener('change', () => { i.checked ? state.apps.add(i.value) : state.apps.delete(i.value); apply(); }));
  methodInputs.forEach((i) => i.addEventListener('change', () => { i.checked ? state.methods.add(i.value) : state.methods.delete(i.value); apply(); }));
  let searchTimer;
  search.addEventListener('input', () => {
    clearTimeout(searchTimer);
    searchClear.hidden = !search.value;
    searchTimer = setTimeout(() => { state.q = search.value.trim(); apply(); }, 180);
  });
  search.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); clearTimeout(searchTimer); state.q = search.value.trim(); apply(); } });
  searchClear.addEventListener('click', () => { state.q = ''; apply(); search.focus(); });
  sortSelect.addEventListener('change', () => { state.sort = sortSelect.value; apply(); });
  document.addEventListener('click', (e) => {
    if (e.target.closest('[data-reset]')) { reset(); return; }
    const chip = e.target.closest('[data-chip-kind]');
    if (chip) {
      const { chipKind: kind, chipValue: value } = chip.dataset;
      if (kind === 'cat') state.cat = 'all';
      if (kind === 'stock') state.inStock = false;
      if (kind === 'app') state.apps.delete(value);
      if (kind === 'method') state.methods.delete(value);
      if (kind === 'q') state.q = '';
      apply();
      (chips.querySelector('button') || search).focus();
    }
  });
  filtersToggle?.addEventListener('click', () => {
    const open = filtersToggle.getAttribute('aria-expanded') !== 'true';
    filtersToggle.setAttribute('aria-expanded', String(open));
    filters.classList.toggle('is-open', open);
  });

  /* ---------- Старт: параметры из адреса (?cat=, ?q=) ---------- */
  const params = new URLSearchParams(location.search);
  const cat = params.get('cat');
  if (cat && data.cats[cat]) state.cat = cat;
  if (params.get('q')) state.q = params.get('q').trim();
  if (state.cat !== 'all' || state.q) apply(false);
  else { syncControls(); renderChips(); }
})();
