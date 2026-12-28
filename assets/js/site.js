// Huurre Studio: small enhancements. Every page works without this file:
// search boxes are plain forms, lists show every title, galleries scroll.
(() => {
  'use strict';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  // Lower case without accents, the same way the build writes data-words
  const fold = s => s.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().trim();
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // Every word typed must start a word in the haystack: "spi sol" finds Spider Solitaire
  const matches = (words, q) => q.split(/\s+/).every(part => (' ' + words).includes(' ' + part));

  // ---------------------------------------------------------------- suggestions
  let catalog;
  const loadCatalog = () => catalog ||= fetch('/catalog.json').then(r => r.json()).catch(() => []);

  function score(item, q) {
    const name = fold(item.n);
    if (name === q) return 0;
    if (name.startsWith(q)) return 1;
    if ((' ' + name).includes(' ' + q)) return 2;
    return 3;
  }

  function mark(text, q) {
    const i = fold(text).indexOf(q.split(/\s+/)[0]);
    if (!q || i < 0) return esc(text);
    const n = q.split(/\s+/)[0].length;
    return esc(text.slice(0, i)) + '<mark>' + esc(text.slice(i, i + n)) + '</mark>' + esc(text.slice(i + n));
  }

  $$('input[data-suggest]').forEach((input, n) => {
    const form = input.form;
    const list = document.createElement('ul');
    list.className = 'suggest'; list.id = 'suggest-' + n; list.setAttribute('role', 'listbox'); list.hidden = true;
    list.setAttribute('aria-label', 'Suggestions');
    form.append(list);
    input.setAttribute('role', 'combobox'); input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-expanded', 'false'); input.setAttribute('aria-controls', list.id);
    let active = -1, results = [];

    const close = () => { list.hidden = true; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); active = -1; };
    const setActive = i => {
      const opts = $$('[role=option]', list);
      opts.forEach((o, k) => o.setAttribute('aria-selected', k === i ? 'true' : 'false'));
      active = i;
      if (opts[i]) { input.setAttribute('aria-activedescendant', opts[i].id); opts[i].scrollIntoView({ block: 'nearest' }); }
      else input.removeAttribute('aria-activedescendant');
    };
    async function update() {
      const q = fold(input.value);
      if (!q) return close();
      const all = await loadCatalog();
      if (fold(input.value) !== q) return; // a newer keystroke won
      results = all.filter(i => matches(i.w, q)).sort((a, b) => score(a, q) - score(b, q) || a.n.localeCompare(b.n)).slice(0, 7);
      const rows = results.map((i, k) => `<li role="option" id="${list.id}-${k}" aria-selected="false" data-href="/${i.s}/">
        <img src="${i.i}" width="40" height="40" alt=""><span><strong>${mark(i.n, q)}</strong><small>${esc(i.u)} · ${i.st === 'out' ? 'Out now' : 'Coming soon'}</small></span></li>`);
      rows.push(results.length
        ? `<li role="option" id="${list.id}-all" class="suggest-all" aria-selected="false" data-href="/search/?q=${encodeURIComponent(input.value.trim())}">See all results for “${esc(input.value.trim())}”</li>`
        : `<li class="suggest-none">No title matches “${esc(input.value.trim())}”. Try a genre, like card or puzzle.</li>`);
      list.innerHTML = rows.join('');
      list.hidden = false; input.setAttribute('aria-expanded', 'true'); active = -1;
    }
    input.addEventListener('focus', loadCatalog, { once: true });
    input.addEventListener('input', update);
    input.addEventListener('keydown', e => {
      const opts = $$('[role=option]', list);
      if (e.key === 'ArrowDown' && !list.hidden) { e.preventDefault(); setActive((active + 1) % opts.length); }
      else if (e.key === 'ArrowUp' && !list.hidden) { e.preventDefault(); setActive((active - 1 + opts.length) % opts.length); }
      else if (e.key === 'Escape') { if (!list.hidden) { e.preventDefault(); close(); } else input.blur(); }
      else if (e.key === 'Enter' && active >= 0 && opts[active]) { e.preventDefault(); location.href = opts[active].dataset.href; }
    });
    list.addEventListener('mousedown', e => e.preventDefault()); // keep focus in the box
    list.addEventListener('click', e => { const o = e.target.closest('[data-href]'); if (o) location.href = o.dataset.href; });
    input.addEventListener('blur', () => setTimeout(close, 100));
  });

  // "/" focuses the header search, as on many sites; not while typing elsewhere
  document.addEventListener('keydown', e => {
    if (e.key !== '/' || e.metaKey || e.ctrlKey || e.altKey) return;
    const t = e.target;
    if (t.closest('input, textarea, select, [contenteditable]')) return;
    const box = [...$$('input[data-suggest]')].find(i => i.offsetParent !== null);
    if (box) { e.preventDefault(); box.focus(); }
  });

  // ---------------------------------------------------------- browse lists
  // Filters, sorts and pages the tiles already on the page. The state lives in
  // the address (so it can be shared) and in history.state (so Back restores
  // how far you had scrolled and how many you had opened).
  $$('[data-browse]').forEach(root => {
    const list = $('[data-list]', root);
    const tiles = $$('.tile', list);
    const filter = $('[data-filter]', root), status = $('[data-status]', root), sort = $('[data-sort]', root);
    const more = $('[data-more]', root), countEl = $('[data-count]', root), empty = $('[data-empty]', root);
    const size = +root.dataset.pageSize || 24;
    const url = new URL(location.href);
    const saved = history.state && history.state.browse;
    filter.value = url.searchParams.get('q') || '';
    status.value = url.searchParams.get('status') || '';
    sort.value = url.searchParams.get('sort') || 'new';
    let shown = saved ? saved.shown : size;
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';

    function apply(keepShown) {
      const q = fold(filter.value), st = status.value;
      const order = sort.value === 'az'
        ? (a, b) => a.dataset.name.localeCompare(b.dataset.name)
        : (a, b) => b.dataset.added.localeCompare(a.dataset.added) || a.dataset.name.localeCompare(b.dataset.name);
      const hits = tiles.filter(t => (!st || t.dataset.status === st) && (!q || matches(t.dataset.words, q))).sort(order);
      if (!keepShown) shown = size;
      const frag = document.createDocumentFragment();
      hits.forEach(t => frag.append(t));
      tiles.forEach(t => t.classList.add('is-hidden'));
      list.append(frag);
      hits.slice(0, shown).forEach(t => t.classList.remove('is-hidden'));
      const total = tiles.length;
      countEl.textContent = hits.length === total ? `${total} ${total === 1 ? 'title' : 'titles'}`
        : `${hits.length} of ${total} ${total === 1 ? 'title' : 'titles'}`;
      const left = hits.length - shown;
      more.hidden = left <= 0;
      more.textContent = `Show ${Math.min(left, size)} more`;
      empty.hidden = hits.length > 0;
      $('[data-empty-q]', root).textContent = filter.value.trim() || 'these filters';
      // remember: address for sharing, state for Back
      const u = new URL(location.href);
      for (const [k, v] of [['q', filter.value.trim()], ['status', st], ['sort', sort.value === 'new' ? '' : sort.value]]) v ? u.searchParams.set(k, v) : u.searchParams.delete(k);
      history.replaceState({ ...(history.state || {}), browse: { shown, y: saved && restoring ? saved.y : scrollY } }, '', u);
    }
    let t;
    filter.addEventListener('input', () => { clearTimeout(t); t = setTimeout(() => apply(false), 120); });
    status.addEventListener('change', () => apply(false));
    sort.addEventListener('change', () => apply(false));
    more.addEventListener('click', () => {
      const first = shown;
      shown += size; apply(true);
      // move focus to the first newly shown title, so keyboard users carry on from there
      const next = $$('.tile:not(.is-hidden) a', list)[first];
      if (next) next.focus({ preventScroll: false });
    });
    $('[data-clear]', root).addEventListener('click', () => { filter.value = ''; status.value = ''; apply(false); filter.focus(); });
    const save = () => history.replaceState({ ...(history.state || {}), browse: { shown, y: scrollY } }, '', location.href);
    let ticking, restoring = !!saved;
    addEventListener('scroll', () => {
      if (ticking || restoring) return; ticking = true;
      requestAnimationFrame(() => { ticking = false; save(); });
    }, { passive: true });
    // the moment of leaving is what Back should return to
    list.addEventListener('click', save, true);
    addEventListener('pagehide', save);
    apply(true);
    if (saved) requestAnimationFrame(() => { scrollTo(0, saved.y); restoring = false; save(); });
  });

  // -------------------------------------------------- simple name filters
  // Support's "find your game" list and the privacy table
  function nameFilter(input, items, emptyEl) {
    input.addEventListener('input', () => {
      const q = fold(input.value); let n = 0;
      items.forEach(el => { const ok = !q || matches(el.dataset.words, q); el.hidden = !ok; n += ok; });
      if (emptyEl) emptyEl.hidden = n > 0;
    });
  }
  $$('[data-picker]').forEach(p => nameFilter($('[data-pick]', p), $$('[data-pick-list] > li', p), $('[data-pick-empty]', p)));
  $$('[data-table-filter]').forEach(i => nameFilter(i, $$('[data-table] tbody tr')));

  // -------------------------------------------------------------- galleries
  $$('[data-gallery]').forEach(g => {
    const nav = g.parentElement.querySelector('[data-gallery-nav]');
    if (!nav) return;
    const [prev, next] = $$('button', nav);
    const sync = () => {
      const max = g.scrollWidth - g.clientWidth - 2;
      nav.hidden = max <= 0;
      prev.disabled = g.scrollLeft <= 2; next.disabled = g.scrollLeft >= max;
    };
    const smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    $$('button', nav).forEach(b => b.addEventListener('click', () => g.scrollBy({ left: +b.dataset.dir * g.clientWidth * 0.8, behavior: smooth })));
    g.addEventListener('scroll', sync, { passive: true });
    addEventListener('resize', sync);
    $$('img', g).forEach(i => i.complete || i.addEventListener('load', sync, { once: true }));
    sync();
  });

  // ------------------------------------------------- the studio twig grows once
  const twig = $('.studio .twig');
  if (twig && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    twig.classList.add('is-growing'); twig.style.animationPlayState = 'paused';
    $$('.twig-needle', twig).forEach(n => n.style.animationPlayState = 'paused');
    new IntersectionObserver((es, o) => es.forEach(e => {
      if (!e.isIntersecting) return;
      $$('.twig-needle', twig).forEach(n => n.style.animationPlayState = 'running');
      o.disconnect();
    }), { threshold: 0.4 }).observe(twig);
  }
})();
