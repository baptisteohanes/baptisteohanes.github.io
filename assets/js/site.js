(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.classList.add('js');

  const burger = document.querySelector('.burger');
  const menu = document.getElementById('menu');
  if (burger && menu) {
    burger.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
  }

  const bar = document.querySelector('.progress i');
  const top = document.querySelector('.totop');
  const onScroll = () => {
    const h = root.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${h > 0 ? scrollY / h : 0})`;
    if (top) top.classList.toggle('show', scrollY > innerHeight * 0.8);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (top) top.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));

  document.querySelectorAll('.stagger').forEach((g) => {
    [...g.children].forEach((c, i) => {
      c.classList.add('rv');
      if (!c.style.getPropertyValue('--i')) c.style.setProperty('--i', Math.min(i, 8));
    });
  });

  const fmt = (n, dec) => n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
  const label = (el, v) => { el.textContent = (el.dataset.pre || '') + fmt(v, +(el.dataset.dec || 0)) + (el.dataset.suf || ''); };
  const count = (el) => {
    if (el.dataset.done) return;
    el.dataset.done = '1';
    const to = +el.dataset.to;
    if (reduce) { label(el, to); return; }
    const t0 = performance.now() + 150, dur = 1400;
    const step = (t) => {
      const p = Math.max(0, Math.min(1, (t - t0) / dur));
      label(el, to * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if (!reduce) document.querySelectorAll('[data-to]').forEach((el) => label(el, 0));

  const grow = (scope) => scope.querySelectorAll('[data-w]').forEach((i) => { i.style.width = i.dataset.w; });

  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target;
      el.classList.add('in');
      io.unobserve(el);
      if (el.dataset.to) count(el);
      el.querySelectorAll('[data-to]').forEach(count);
      grow(el);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rv, [data-to], .bars, .stack').forEach((el) => io.observe(el));

  // Animated flows: a token lights each step in turn and the caption says what happens.
  document.querySelectorAll('.flow[data-anim]').forEach((flow) => {
    const steps = [...flow.querySelectorAll('.step')];
    const cap = flow.nextElementSibling && flow.nextElementSibling.classList.contains('flow-cap') ? flow.nextElementSibling : null;
    let i = -1, timer = null, visible = false, paused = false;
    const show = (n) => {
      i = n;
      steps.forEach((s, k) => { s.classList.toggle('on', k === n); s.classList.toggle('done', k < n); });
      if (cap) {
        cap.innerHTML = `<i>${n + 1}</i><span></span>`;
        cap.querySelector('span').textContent = steps[n].dataset.say || steps[n].innerText.replace(/\s+/g, ' ');
      }
    };
    const tick = () => { if (visible && !paused) show((i + 1) % steps.length); };
    steps.forEach((s, k) => {
      s.tabIndex = 0;
      const pick = () => { paused = true; show(k); };
      s.addEventListener('click', pick);
      s.addEventListener('focus', pick);
    });
    flow.addEventListener('mouseleave', () => { paused = false; });
    if (reduce) { show(0); return; }
    new IntersectionObserver(([e]) => {
      visible = e.isIntersecting;
      if (visible && !timer) { tick(); timer = setInterval(tick, +(flow.dataset.anim || 2600)); }
      if (!visible && timer) { clearInterval(timer); timer = null; }
    }, { threshold: 0.35 }).observe(flow);
  });

  // Presentation workflow: three endings light their own path through the states.
  document.querySelectorAll('.psm').forEach((psm) => {
    const btns = [...psm.querySelectorAll('.tabs button')];
    const states = [...psm.querySelectorAll('.st[data-id]')];
    const gates = [...psm.querySelectorAll('.gate[data-g]')];
    const story = psm.querySelector('.story');
    let run = 0;
    const play = (btn) => {
      const id = ++run;
      btns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
      psm.style.setProperty('--c', btn.style.getPropertyValue('--c'));
      const path = btn.dataset.path.split(' ');
      const lit = (btn.dataset.gates || '').split(' ');
      story.textContent = btn.dataset.story;
      gates.forEach((g) => g.classList.toggle('lit', lit.includes(g.dataset.g)));
      states.forEach((s) => { s.classList.remove('lit', 'cur'); s.classList.toggle('dim', !path.includes(s.dataset.id)); });
      if (reduce) { path.forEach((p) => psm.querySelector(`[data-id="${p}"]`).classList.add('lit')); return; }
      path.forEach((p, k) => setTimeout(() => {
        if (id !== run) return;
        states.forEach((s) => s.classList.remove('cur'));
        const s = psm.querySelector(`[data-id="${p}"]`);
        s.classList.add('lit', 'cur');
      }, 450 * k));
    };
    btns.forEach((b) => b.addEventListener('click', () => play(b)));
    if (btns[0]) play(btns[0]);
  });

  // Journey filters.
  document.querySelectorAll('.filters').forEach((f) => {
    const btns = [...f.querySelectorAll('button')];
    const cards = [...document.querySelectorAll(f.dataset.target)];
    btns.forEach((b) => b.addEventListener('click', () => {
      btns.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      const v = b.dataset.f;
      cards.forEach((c) => { c.hidden = v !== 'all' && !c.dataset.aud.split(' ').includes(v); });
    }));
  });

  // One video at a time.
  const vids = [...document.querySelectorAll('video')];
  vids.forEach((v) => v.addEventListener('play', () => vids.forEach((o) => { if (o !== v) o.pause(); })));
})();
