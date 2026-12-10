/* 页头右上角校园背景：按页面固定起始图，定时轮换，淡出淡入。 */
(function () {
  var el = document.getElementById('heroBg');
  var list = window.CAMPUS_IMAGES || [];
  if (!el || !list.length) return;

  var base = el.getAttribute('data-base') || '../../';
  var idx = 0;
  var path = location.pathname || '';
  for (var i = 0; i < path.length; i++) {
    idx = (idx * 31 + path.charCodeAt(i)) >>> 0;
  }
  idx %= list.length;

  function setImage(n) {
    el.style.backgroundImage = 'url("' + base + list[n] + '")';
  }

  function paint(n) {
    el.style.opacity = '0';
    window.setTimeout(function () {
      setImage(n);
      el.style.opacity = '';
    }, 560);
  }

  // 首屏直接显示，不淡入，避免打开页面瞬间出现空白
  setImage(idx);
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  window.setInterval(function () {
    idx = (idx + 1) % list.length;
    paint(idx);
  }, 60000);
})();
