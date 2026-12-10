/* 一级标签切换：主要内容 / 可视化演示 / 书后习题 / 历年真题 / 知识点扩展 / 真实系统实现
   可视化脚本首次打开才注入，避免容器隐藏时取到的尺寸为 0。 */
(function () {
  var KEYS = ['content', 'viz', 'exercise', 'zhenti', 'extend', 'shixian'];

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- 可视化脚本：按需加载 ---------- */
  var vizLoaded = false;
  function ensureViz() {
    if (vizLoaded) return;
    var pane = $('.tabpane[data-pane="viz"]');
    var src = pane && pane.getAttribute('data-script');
    if (!src) return;
    vizLoaded = true;
    var s = document.createElement('script');
    s.src = src;
    document.body.appendChild(s);
  }

  /* ---------- 一级标签 ---------- */
  function setTab(key) {
    if (KEYS.indexOf(key) < 0) key = 'content';
    $$('.tabbar-main .tab').forEach(function (t) {
      var on = t.getAttribute('data-tab') === key;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    $$('.tabpane').forEach(function (p) {
      p.classList.toggle('on', p.getAttribute('data-pane') === key);
    });
    if (key === 'viz') ensureViz();
  }

  /* ---------- 真实系统实现里的操作系统标签 ---------- */
  function setOs(btn) {
    var bar = btn.closest('.tabbar-os');
    if (!bar) return;
    var key = btn.getAttribute('data-os');
    $$('.tab', bar).forEach(function (t) {
      var on = t === btn;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    $$('.os-pane').forEach(function (p) {
      p.classList.toggle('on', p.getAttribute('data-os') === key);
    });
    try { sessionStorage.setItem('osTab', key); } catch (e) {}
  }

  function writeHash(k) {
    try {
      if (history.replaceState) history.replaceState(null, '', k === 'content' ? location.pathname : '#' + k);
      else if (k !== 'content') location.hash = k;
    } catch (e) {}
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('.tab') : null;
    if (!btn) return;
    e.preventDefault();
    if (btn.hasAttribute('data-tab')) {
      var k = btn.getAttribute('data-tab');
      setTab(k);
      writeHash(k);
    } else if (btn.hasAttribute('data-os')) {
      setOs(btn);
    }
  });

  window.addEventListener('hashchange', function () {
    setTab((location.hash || '').replace('#', ''));
  });

  document.addEventListener('DOMContentLoaded', function () {
    setTab((location.hash || '').replace('#', ''));
    try {
      var k = sessionStorage.getItem('osTab');
      var b = k && $('.tabbar-os .tab[data-os="' + k + '"]');
      if (b) setOs(b);
    } catch (e) {}
  });
})();
