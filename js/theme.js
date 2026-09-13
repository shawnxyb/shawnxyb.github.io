(() => {
  let theme;
  try { theme = localStorage.getItem('theme'); } catch (_) { /* Storage can be disabled. */ }
  const dark = theme === 'dark' || (theme !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.classList.toggle('dark', dark);
})();
