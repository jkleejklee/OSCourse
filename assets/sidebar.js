/* 左侧常驻菜单：移动端抽屉 + 当前项自动滚入视野 */
(function () {
  var side = document.getElementById('side');
  var btn = document.getElementById('sideBtn');
  var mask = document.getElementById('sideMask');
  var close = document.getElementById('sideClose');

  function setOpen(open) {
    if (!side) return;
    side.classList.toggle('open', open);
    if (mask) mask.classList.toggle('on', open);
    document.body.classList.toggle('side-open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  }

  if (btn) btn.addEventListener('click', function () { setOpen(true); });
  if (mask) mask.addEventListener('click', function () { setOpen(false); });
  if (close) close.addEventListener('click', function () { setOpen(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.keyCode === 27) setOpen(false);
  });

  // 当前知识点在菜单里居中显示，长列表打开时不必手动找
  var on = document.querySelector('.side-item.on');
  var nav = document.querySelector('.side-nav');
  if (on && nav) {
    var target = on.offsetTop - nav.clientHeight / 2 + on.offsetHeight / 2;
    nav.scrollTop = Math.max(0, target);
  }
})();
