(() => {
  'use strict';
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const root = document.documentElement;
  root.classList.add('js');

  /* ظهور تدريجي */
  const io = 'IntersectionObserver' in window
    ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -40px' })
    : null;
  $$('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  /* شريط التقدم */
  let ticking = false;
  addEventListener('scroll', () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const max = root.scrollHeight - innerHeight;
      root.style.setProperty('--p', max > 0 ? scrollY / max : 0);
      ticking = false;
    });
  }, { passive: true });

  /* إضاءة تتبع المؤشر */
  $$('.card, .cat').forEach(el => el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--mx', `${e.clientX - r.left}px`);
    el.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  /* القائمة */
  const burger = $('.burger'), nav = $('#nav');
  const setNav = open => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
  burger.addEventListener('click', () => setNav(!nav.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setNav(false); });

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
    $$('[data-filter]').forEach(x => x.classList.toggle('on', x === b));
    apply();
  }));

  /* قائمة طلب عرض السعر */
  const KEY = 'ah-quote';
  let cart = [];
  try { cart = JSON.parse(localStorage.getItem(KEY)) || []; } catch { /* التخزين غير متاح */ }
  const list = $('#items'), count = $('#count'), fab = $('.fab.cart');
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(cart)); } catch { /* تجاهل */ } };
  const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
  const render = () => {
    list.replaceChildren(...cart.map((it, i) => {
      const qty = el('input', { type: 'number', min: 1, value: it.qty, ariaLabel: 'الكمية' });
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
    toastTimer = setTimeout(() => t.classList.remove('show'), 2200);
  };
  const add = (p, size = '') => {
    const found = cart.find(i => i.id === p.id && i.size === size);
    if (found) found.qty++; else cart.push({ id: p.id, name: p.name, size, qty: 1 });
    save(); render(); toast('اتضاف لقائمة الطلب ✓');
    fab.classList.remove('bump'); void fab.offsetWidth; fab.classList.add('bump');
  };
  render();

  const drawer = $('#drawer'), modal = $('#modal');
  fab.addEventListener('click', () => drawer.showModal());
  [drawer, modal].forEach(d => d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-close]')) d.close(); }));
  modal.addEventListener('close', () => $('#gallery').replaceChildren());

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

  /* نافذة المنتج */
  let current = null, size = '';
  const open = card => {
    current = JSON.parse(card.dataset.product); size = '';
    $('#mt').textContent = current.name;
    const desc = $('.body > p:not(.en)', card).cloneNode(true);
    $('#mdesc').replaceChildren(desc, $('.specs', card).cloneNode(true));
    const g = $('#gallery');
    if (current.images.length) {
      const main = el('img', { className: 'main', src: current.images[0], alt: current.name });
      g.replaceChildren(main);
      if (current.images.length > 1) {
        const thumbs = el('div', { className: 'thumbs' });
        current.images.forEach((src, i) => {
          const b = el('button', { type: 'button', className: i ? '' : 'on', ariaLabel: `صورة ${i + 1}` }, el('img', { src, alt: '', loading: 'lazy' }));
          b.addEventListener('click', () => { main.src = src; $$('button', thumbs).forEach(x => x.classList.toggle('on', x === b)); });
          thumbs.append(b);
        });
        g.append(thumbs);
      }
    } else {
      g.replaceChildren($('.shot .art', card).cloneNode(true));
    }
    current.videos.forEach(src => g.append(el('video', { src, controls: true, preload: 'metadata', playsInline: true, className: 'main' })));
    $('#msizes').replaceChildren(...current.sizes.map(s => {
      const b = el('button', { type: 'button', textContent: s });
      b.addEventListener('click', () => { size = size === s ? '' : s; $$('#msizes button').forEach(x => x.classList.toggle('on', x.textContent === size)); });
      return b;
    }));
    modal.showModal();
  };
  $('#madd').addEventListener('click', () => { add(current, size); modal.close(); });

  document.addEventListener('click', e => {
    const card = e.target.closest('.card');
    if (card && e.target.closest('[data-open]')) open(card);
    const a = e.target.closest('[data-add]');
    if (card && a) {
      add(JSON.parse(card.dataset.product));
      a.classList.add('added'); setTimeout(() => a.classList.remove('added'), 900);
    }
  });

  /* فيديو واحد يعمل في المرة */
  document.addEventListener('play', e => $$('video').forEach(v => { if (v !== e.target) v.pause(); }), true);
})();
