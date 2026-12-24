{
  const all = (s, r = document) => [...r.querySelectorAll(s)];

  // Header: phone menu and the Academics dropdown
  const head = document.querySelector('.head'), menu = head.querySelector('.menu'), nav = head.querySelector('nav');
  const drop = head.querySelector('.drop'), dropBtn = drop.querySelector('button');
  const setDrop = open => { drop.classList.toggle('open', open); dropBtn.setAttribute('aria-expanded', open); };
  const setMenu = open => {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', open);
    menu.querySelector('span').textContent = open ? 'Close' : 'Menu';
    document.documentElement.classList.toggle('lock', open);
    if (!open) setDrop(false);
  };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  dropBtn.addEventListener('click', () => setDrop(!drop.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('click', e => { if (!head.contains(e.target)) setMenu(false); else if (!drop.contains(e.target) && !menu.contains(e.target)) setDrop(false); });
  head.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (drop.classList.contains('open')) { setDrop(false); dropBtn.focus(); }
    else if (nav.classList.contains('open')) { setMenu(false); menu.focus(); }
  });

  // Programs: pick an age group
  const tabs = all('.ages button'), stages = all('.stage');
  const pick = n => {
    tabs.forEach((b, i) => b.setAttribute('aria-pressed', i === n));
    stages.forEach((s, i) => { s.hidden = i !== n; });
  };
  tabs.forEach((b, i) => b.addEventListener('click', () => pick(i)));
  // Links such as #primary open that age group
  const pickFromHash = () => {
    const n = stages.findIndex(s => '#' + s.id === location.hash);
    if (n < 0) return;
    pick(n);
    document.getElementById('programs').scrollIntoView();
  };
  // The same age link can be used twice in a row, when the address does not change
  document.addEventListener('click', e => { 
    const h = e.target.closest('a')?.hash;
    if (h && h === location.hash && stages.some(s => '#' + s.id === h)) { e.preventDefault(); pickFromHash(); }
  });
  if (tabs.length) { pick(0); pickFromHash(); addEventListener('hashchange', pickFromHash); addEventListener('load', pickFromHash); }

  // Contact form: prepares an email to the school (the site has no mail server of its own)
  const form = document.querySelector('form');
  if (form) {
    const done = form.querySelector('.done'), text = done.querySelector('pre');
    form.addEventListener('submit', e => {
      e.preventDefault();
      const f = new FormData(form), v = k => (f.get(k) || '').trim();
      const line = (label, key) => v(key) ? `${label}: ${v(key)}` : null;
      const body = [line('Name', 'name'), line('Campus', 'campus'), line('Course of study', 'course'),
        line('Email', 'email'), line('Phone', 'phone'), '', v('message')].filter(x => x !== null).join('\n');
      text.textContent = body;
      done.querySelector('a').href = `mailto:info@cityschoolmm.com?subject=${encodeURIComponent('Inquiry from ' + v('name'))}&body=${encodeURIComponent(body)}`;
      done.hidden = false;
      done.focus();
    });
    done.querySelector('button').addEventListener('click', async e => {
      const b = e.currentTarget;
      try { await navigator.clipboard.writeText(text.textContent); b.textContent = 'Copied'; }
      catch { getSelection().selectAllChildren(text); b.textContent = 'Selected, now copy it'; }
    });
  }

  // Single-page version: show the view named in the address
  const views = all('[data-view]');
  if (views.length) {
    const show = () => {
      let el = document.getElementById(location.hash.slice(1)) || views[0];
      if (el.classList.contains('stage')) el = document.getElementById('programs');
      const view = el.closest('[data-view]') || views[0];
      views.forEach(v => { v.hidden = v !== view; });
      const key = view.id.startsWith('blog') ? 'blogs' : view.id;
      all('.head nav a').forEach(a => a.getAttribute('href') === '#' + key ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
      if (el === view) scrollTo({ top: 0, behavior: 'instant' }); else el.scrollIntoView();
    };
    addEventListener('hashchange', show);
    show();
  }
}
