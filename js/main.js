const themeToggle = document.getElementById('themeToggle');
const syncTheme = () => {
  const dark = document.documentElement.classList.contains('dark');
  themeToggle.textContent = dark ? '☀' : '◐';
  themeToggle.setAttribute('aria-label', dark ? '切换到浅色主题' : '切换到深色主题');
};
let manualTheme = false;
themeToggle.hidden = false;
syncTheme();
themeToggle.addEventListener('click', () => {
  const dark = document.documentElement.classList.toggle('dark');
  manualTheme = true;
  try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch (_) { /* Keep the theme usable without storage. */ }
  syncTheme();
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', event => {
  let saved;
  try { saved = localStorage.getItem('theme'); } catch (_) { /* Use session preference. */ }
  if (!manualTheme && saved !== 'dark' && saved !== 'light') {
    document.documentElement.classList.toggle('dark', event.matches);
    syncTheme();
  }
});
const search = document.getElementById('projectSearch');
if (search) {
  const cards = [...document.querySelectorAll('.project-card')];
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const count = document.getElementById('resultCount');
  let category = 'all';
  document.querySelector('.project-tools').hidden = false;
  count.hidden = false;
  const filter = () => {
    const query = search.value.trim().toLocaleLowerCase();
    let visible = 0;
    cards.forEach(card => {
      const match = (category === 'all' || card.dataset.category === category) && card.textContent.toLocaleLowerCase().includes(query);
      card.hidden = !match;
      if (match) visible++;
    });
    count.textContent = `显示 ${visible} / ${cards.length} 个项目`;
    document.getElementById('emptyState').hidden = visible > 0;
  };
  buttons.forEach(button => button.addEventListener('click', () => {
    category = button.dataset.filter;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    filter();
  }));
  search.addEventListener('input', filter);
  filter();
}
