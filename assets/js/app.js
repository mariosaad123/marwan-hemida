(() => {
  'use strict';
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };

  /* ظهور تدريجي */
  document.documentElement.classList.add('js');
  const io = 'IntersectionObserver' in window
    ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -40px' })
    : null;
  $$('.reveal').forEach(n => io ? io.observe(n) : n.classList.add('in'));

  /* شريط التقدم */
  let ticking = false;
  addEventListener('scroll', () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const root = document.documentElement, max = root.scrollHeight - innerHeight;
      root.style.setProperty('--p', max > 0 ? scrollY / max : 0);
      ticking = false;
    });
  }, { passive: true });

  /* إضاءة تتبع المؤشر */
  $$('.card, .cat').forEach(n => n.addEventListener('pointermove', e => {
    const r = n.getBoundingClientRect();
    n.style.setProperty('--mx', `${e.clientX - r.left}px`);
    n.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  /* القائمة */
  const burger = $('.burger'), nav = $('#nav');
  const setNav = open => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
  burger.addEventListener('click', () => setNav(!nav.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setNav(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') setNav(false); });
  document.addEventListener('click', e => { if (!e.target.closest('.top')) setNav(false); });

  /* بحث وفلترة (مع توحيد الحروف العربية) */
  const norm = s => s.toLowerCase().replace(/[ً-ْـ]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي');
  const q = $('#q'), cards = $$('.card'), none = $('#none');
  let filter = 'all';
  const apply = () => {
    const words = norm(q ? q.value : '').split(/\s+/).filter(Boolean);
    let shown = 0;
    cards.forEach(c => {
      const text = norm(c.dataset.search);
      const ok = (filter === 'all' || c.dataset.cat === filter) && words.every(w => text.includes(w));
      c.hidden = !ok;
      if (ok) { shown++; c.classList.add('in'); }
    });
    if (none) none.hidden = shown > 0;
  };
  if (q) q.addEventListener('input', apply);
  $$('[data-filter]').forEach(b => b.addEventListener('click', () => {
    filter = b.dataset.filter;
    $$('[data-filter]').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    apply();
  }));

  /* قائمة طلب عرض السعر */
  const KEY = 'mh-quote';
  let cart = [];
  try { cart = JSON.parse(localStorage.getItem(KEY)) || []; } catch { /* التخزين غير متاح */ }
  const list = $('#items'), count = $('#count'), fab = $('.fab.cart');
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(cart)); } catch { /* تجاهل */ } };
  const render = () => {
    list.replaceChildren(...cart.map((it, i) => {
      const qty = el('input', { type: 'number', min: 1, value: it.qty, ariaLabel: 'الكمية', inputMode: 'numeric' });
      qty.addEventListener('change', () => { it.qty = Math.max(1, parseInt(qty.value, 10) || 1); qty.value = it.qty; save(); });
      const del = el('button', { type: 'button', textContent: '×', ariaLabel: 'حذف' });
      del.addEventListener('click', () => { cart.splice(i, 1); save(); render(); });
      return el('li', {}, el('div', {}, el('b', { textContent: it.name }), el('small', { textContent: it.size ? `المقاس: ${it.size}` : 'المقاس: يتحدد' })), qty, del);
    }));
    count.textContent = cart.length;
    count.hidden = !cart.length;
  };
  let toastTimer;
  const toast = msg => {
    const t = $('#toast');
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove('show'), 2000);
  };
  const add = (p, size = '') => {
    const found = cart.find(i => i.id === p.id && i.size === size);
    if (found) found.qty++; else cart.push({ id: p.id, name: p.name, size, qty: 1 });
    save(); render(); toast('اتضاف لقائمة الطلب ✓');
    fab.classList.remove('bump'); void fab.offsetWidth; fab.classList.add('bump');
  };
  render();

  const drawer = $('#drawer'), modal = $('#modal'), stage = $('#stage'), thumbs = $('#thumbs');
  fab.addEventListener('click', () => drawer.showModal());
  [drawer, modal].forEach(d => d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-close]')) d.close(); }));
  modal.addEventListener('close', () => stage.replaceChildren());

  $('#send').addEventListener('click', () => {
    const v = id => $(id).value.trim();
    const lines = ['السلام عليكم، محتاج عرض سعر:'];
    cart.forEach((i, n) => lines.push(`${n + 1}) ${i.name}${i.size ? ` – مقاس ${i.size}` : ''} – الكمية: ${i.qty}`));
    if (!cart.length) lines.push('(هكتب البنود في الرسالة)');
    if (v('#cname')) lines.push(`الاسم: ${v('#cname')}`);
    if (v('#cplace')) lines.push(`مكان المشروع: ${v('#cplace')}`);
    if (v('#cnote')) lines.push(`ملاحظات: ${v('#cnote')}`);
    window.open(`https://wa.me/${document.body.dataset.wa}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
  });

  /* نافذة المنتج: صور وفيديو */
  let current = null, size = '';
  const open = card => {
    current = JSON.parse(card.dataset.product); size = '';
    $('#mt').textContent = current.name;
    $('#mdesc').replaceChildren(...$('.info', card).cloneNode(true).childNodes);
    const items = [
      ...current.images.map(src => ({ src })),
      ...current.videos.map(v => ({ src: v.src, poster: v.poster, video: true })),
    ];
    const buttons = items.map((m, i) => {
      const b = el('button', { type: 'button', ariaLabel: m.video ? 'فيديو' : `صورة ${i + 1}` }, el('img', { src: m.video ? m.poster : m.src, alt: '', loading: 'lazy' }));
      if (m.video) b.insertAdjacentHTML('beforeend', '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>');
      b.addEventListener('click', () => show(i));
      return b;
    });
    const show = i => {
      const m = items[i];
      stage.replaceChildren(m.video
        ? el('video', { src: m.src, poster: m.poster, controls: true, playsInline: true, preload: 'metadata' })
        : el('a', { href: m.src, target: '_blank', rel: 'noopener', title: 'افتح الصورة بالحجم الكامل' }, el('img', { src: m.src, alt: current.name })));
      buttons.forEach((b, n) => b.classList.toggle('on', n === i));
    };
    thumbs.replaceChildren(...buttons);
    thumbs.hidden = items.length < 2;
    show(0);
    const chips = current.sizes.map(s => {
      const b = el('button', { type: 'button', textContent: s });
      b.addEventListener('click', () => { size = size === s ? '' : s; chips.forEach(x => x.classList.toggle('on', x.textContent === size)); });
      return b;
    });
    $('#msizes').replaceChildren(...chips);
    modal.showModal();
    modal.scrollTop = 0; thumbs.scrollLeft = 0;
  };
  $('#madd').addEventListener('click', () => { add(current, size); modal.close(); });

  document.addEventListener('click', e => {
    const card = e.target.closest('.card');
    if (!card) return;
    if (e.target.closest('[data-open]')) open(card);
    const a = e.target.closest('[data-add]');
    if (a) {
      add(JSON.parse(card.dataset.product));
      a.classList.add('added'); setTimeout(() => a.classList.remove('added'), 900);
    }
  });

  /* فيديو واحد يعمل في المرة */
  document.addEventListener('play', e => $$('video').forEach(v => { if (v !== e.target) v.pause(); }), true);
})();
