/* ============================================================
   408 操作系统 · PowerPoint 放映风格批注工具（严格按参考图）
   底部工具条 / 笔菜单 / 激光笔 / 橡皮擦 / 清除墨迹 / 矩形放大镜
   纯本地实现，批注按文档坐标保存，滚动时跟随内容。
   ============================================================ */
(function(){
  'use strict';
  if (window.__annLoaded) return;
  window.__annLoaded = true;

  var ICON = {
    pen:        '<svg viewBox="0 0 24 24"><path d="M4 20l1-4.5L15.2 5.3l3.5 3.5L8.5 19 4 20z"/><path d="M14.2 6.3l3.5 3.5"/><path d="M4 20l4.5-1-3.5-3.5L4 20z" fill="currentColor" stroke="none"/></svg>',
    highlighter:'<svg viewBox="0 0 24 24"><path d="M4 20h16"/><path d="M7 15.5l8.2-8.2 3.5 3.5-8.2 8.2H7z"/><path d="M15.2 7.3l1.8-1.8 3.5 3.5-1.8 1.8"/><path d="M7 15.5l3.5 3.5H7z" fill="currentColor" stroke="none"/></svg>',
    eraser:     '<svg viewBox="0 0 24 24"><path d="M3.5 16.5l8.2-8.2 6 6-6.2 6.2h-5L3.5 16.5z"/><path d="M11.7 8.3l6 6"/><path d="M9.5 10.5l6 6"/><path d="M3.5 20.5h17"/></svg>',
    clear:      '<svg viewBox="0 0 24 24"><path d="M5 7h14M9 7V4.5h6V7"/><path d="M7 7l1 12.5h8L17 7"/><path d="M10.5 10.5v6M13.5 10.5v6"/></svg>',
    zoom:       '<svg viewBox="0 0 24 24"><circle cx="10.4" cy="10.4" r="6.4"/><path d="M15 15l5 5"/></svg>'
  };

  // 按用户要求保留参考图第 1、3、5、7、9 个颜色：黑、红、黄、绿、蓝
  var COLORS = [
    { v:'#111111', n:'黑色' }, { v:'#E1251B', n:'红色' },
    { v:'#F6E01B', n:'黄色' }, { v:'#2E9B4F', n:'绿色' },
    { v:'#1E6FBF', n:'蓝色' }
  ];
  var ZOOMS = [1, 1.5, 2, 3];

  var bar, penBtn, penIcon, penMenu, canvas, ctx, lens, lensView, laserDot;
  var zoomCtl, zoomVal;
  var pageZoom = 100;
  var mode = 'browse';                 // browse | pen | eraser | zoom | laser
  var penKind = 'pen';                 // pen | highlighter
  var color = '#E1251B';
  var strokes = [];
  var cur = null, drawing = false, raf = 0;
  var zoomIdx = 0;
  var lensSrcLeft = 0, lensSrcTop = 0, lensShiftX = 0, lensReady = false;
  var lastX = 0, lastY = 0, menuOpen = false;

  function clamp(v, lo, hi){ return Math.max(lo, Math.min(hi, v)); }
  function zoom(){ return ZOOMS[zoomIdx]; }
  function penCfg(){
    return penKind === 'highlighter'
      ? { size:16, alpha:.34 }
      : { size:3, alpha:1 };
  }
  function svg(name, cssColor){
    if (!cssColor) return ICON[name];
    return ICON[name].replace('<svg', '<svg style="color:' + cssColor + '"');
  }

  function rmAll(root, sel){
    var ns = root.querySelectorAll(sel);
    for (var i=ns.length-1;i>=0;i--){
      var el = ns[i];
      if (el.parentNode) el.parentNode.removeChild(el);
    }
  }

  function makeBtn(tool, iconName, label){
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'ann-btn';
    b.setAttribute('data-ann-tool', tool);
    b.setAttribute('aria-label', label);
    b.innerHTML = ICON[iconName || tool];
    return b;
  }

  function buildMenu(){
    penMenu = document.createElement('div');
    penMenu.className = 'ann-menu';
    penMenu.setAttribute('role', 'menu');

    var rows = [
      { id:'laser',       label:'激光笔',                 icon:'dot' },
      { id:'pen',         label:'笔',                     icon:'pen',  c:'#E1251B' },
      { id:'highlighter', label:'荧光笔',                 icon:'highlighter', c:'#2B3440' },
      { id:'eraser',      label:'橡皮擦',                 icon:'eraser', muted:true },
      { id:'clear',       label:'擦除所有墨迹',           icon:'clear',  muted:true }
    ];
    rows.forEach(function(r){
      var row = document.createElement('button');
      row.type = 'button';
      row.className = 'ann-menu-row' + (r.muted ? ' muted' : '');
      row.setAttribute('data-item', r.id);
      row.setAttribute('role', 'menuitem');
      row.innerHTML = (r.icon === 'dot'
        ? '<span class="ann-dot"></span>'
        : svg(r.icon, r.c)) + '<span>' + r.label + '</span>';
      penMenu.appendChild(row);
    });

    var sep = document.createElement('div');
    sep.className = 'ann-menu-sep';
    penMenu.appendChild(sep);

    var sws = document.createElement('div');
    sws.className = 'ann-swatches';
    COLORS.forEach(function(c){
      var s = document.createElement('button');
      s.type = 'button';
      s.className = 'ann-sw' + (c.v === color ? ' on' : '');
      s.style.background = c.v;
      s.setAttribute('data-color', c.v);
      s.setAttribute('aria-label', c.n);
      sws.appendChild(s);
    });
    penMenu.appendChild(sws);
    return penMenu;
  }

  function build(){
    bar = document.createElement('div');
    bar.className = 'ann-bar';
    bar.setAttribute('role', 'toolbar');
    bar.setAttribute('aria-label', '页面批注工具栏');

    var split = document.createElement('div');
    split.className = 'ann-split';
    penBtn = makeBtn('pen', 'pen', '笔');
    penBtn.innerHTML = '<span class="ann-pen-ico">' + ICON.pen + '</span>';
    penIcon = penBtn.querySelector('.ann-pen-ico');
    split.appendChild(penBtn);
    split.appendChild(buildMenu());
    bar.appendChild(split);

    bar.appendChild(makeBtn('zoom', 'zoom', '放大镜'));

    // 页面缩放控件：− 100 +，深色胶囊，与截图一致
    zoomCtl = document.createElement('div');
    zoomCtl.className = 'ann-zoomctl';
    zoomCtl.setAttribute('role', 'group');
    zoomCtl.setAttribute('aria-label', '页面缩放');
    var minus = document.createElement('button');
    minus.type = 'button';
    minus.className = 'ann-zoom-btn';
    minus.setAttribute('data-zoom-step', '-1');
    minus.setAttribute('aria-label', '缩小页面');
    minus.textContent = '−';
    zoomVal = document.createElement('span');
    zoomVal.className = 'ann-zoom-val';
    zoomVal.textContent = '100';
    var plus = document.createElement('button');
    plus.type = 'button';
    plus.className = 'ann-zoom-btn';
    plus.setAttribute('data-zoom-step', '1');
    plus.setAttribute('aria-label', '放大页面');
    plus.textContent = '+';
    zoomCtl.appendChild(minus);
    zoomCtl.appendChild(zoomVal);
    zoomCtl.appendChild(plus);
    bar.appendChild(zoomCtl);

    document.body.appendChild(bar);

    canvas = document.createElement('canvas');
    canvas.className = 'ann-ink';
    canvas.setAttribute('aria-hidden', 'true');
    document.body.appendChild(canvas);
    ctx = canvas.getContext('2d');

    laserDot = document.createElement('div');
    laserDot.className = 'ann-laser-dot';
    document.body.appendChild(laserDot);

    lens = document.createElement('div');
    lens.className = 'ann-lens';
    lensView = document.createElement('div');
    lensView.className = 'ann-lens-view';
    lens.appendChild(lensView);
    document.body.appendChild(lens);
  }

  /* ---------- 菜单 ---------- */
  function closeMenu(){
    if (!menuOpen) return false;
    penMenu.classList.remove('show');
    menuOpen = false;
    return true;
  }
  function toggleMenu(open){
    menuOpen = (typeof open === 'boolean') ? open : !menuOpen;
    penMenu.classList.toggle('show', menuOpen);
  }

  /* ---------- 批注画布 ---------- */
  function fit(){
    if (!canvas) return;
    var dpr = window.devicePixelRatio || 1;
    var w = window.innerWidth, h = window.innerHeight;
    var cw = Math.round(w * dpr), ch = Math.round(h * dpr);
    if (canvas.width !== cw || canvas.height !== ch){
      canvas.width = cw; canvas.height = ch;
      canvas.style.width = w + 'px';
      canvas.style.height = h + 'px';
    }
    redraw();
  }
  function redraw(){
    if (raf) return;
    raf = requestAnimationFrame(function(){
      raf = 0;
      var dpr = window.devicePixelRatio || 1;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, canvas.width / dpr, canvas.height / dpr);
      var sx = window.scrollX || 0, sy = window.scrollY || 0;
      strokes.forEach(function(s){
        if (!s.pts.length) return;
        ctx.save();
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        if (s.type === 'eraser'){
          ctx.globalCompositeOperation = 'destination-out';
          ctx.globalAlpha = 1;
          ctx.strokeStyle = '#000';
          ctx.lineWidth = 22;
        } else {
          ctx.globalAlpha = s.alpha;
          ctx.strokeStyle = s.color;
          ctx.lineWidth = s.size;
        }
        ctx.beginPath();
        var p0 = s.pts[0];
        ctx.moveTo(p0.x - sx, p0.y - sy);
        if (s.pts.length === 1) ctx.lineTo(p0.x - sx + .2, p0.y - sy + .2);
        else for (var i=1;i<s.pts.length;i++) ctx.lineTo(s.pts[i].x - sx, s.pts[i].y - sy);
        ctx.stroke();
        ctx.restore();
      });
    });
  }
  function pt(e){
    return { x: e.clientX + (window.scrollX || 0), y: e.clientY + (window.scrollY || 0) };
  }
  function onDown(e){
    if (mode !== 'pen' && mode !== 'eraser') return;
    e.preventDefault();
    drawing = true;
    if (canvas.setPointerCapture){
      try { canvas.setPointerCapture(e.pointerId); } catch (err){}
    }
    if (mode === 'eraser') cur = { type:'eraser', pts:[pt(e)] };
    else {
      var p = penCfg();
      cur = { type:'pen', color:color, size:p.size, alpha:p.alpha, pts:[pt(e)] };
    }
    strokes.push(cur);
    redraw();
    updateInkActions();
  }
  function onMove(e){
    if (!drawing || !cur) return;
    e.preventDefault();
    cur.pts.push(pt(e));
    redraw();
  }
  function onUp(e){
    if (!drawing) return;
    drawing = false;
    cur = null;
    if (canvas.releasePointerCapture && e.pointerId != null){
      try { canvas.releasePointerCapture(e.pointerId); } catch (err){}
    }
  }
  function clearInk(){
    strokes.length = 0;
    cur = null;
    redraw();
    updateInkActions();
  }
  function updateInkActions(){
    var hasInk = false;
    for (var i=0;i<strokes.length;i++){
      if (strokes[i].type === 'pen'){ hasInk = true; break; }
    }
    Array.prototype.forEach.call(
      penMenu.querySelectorAll('[data-item="eraser"],[data-item="clear"]'),
      function(row){
        row.classList.toggle('muted', !hasInk);
        row.disabled = !hasInk;
      });
  }

  /* ---------- 放大镜：矩形，初始 1:1 ---------- */
  function buildLensSource(){
    var src = document.querySelector('.main-col') || document.body;
    var sr = src.getBoundingClientRect();
    lensSrcLeft = sr.left + (window.scrollX || 0);
    lensSrcTop  = sr.top  + (window.scrollY || 0);
    var clone = src.cloneNode(true);
    rmAll(clone, '.ann-bar,.ann-ink,.ann-lens,.ann-laser-dot,' +
               '.side-mask,.side-btn,.vid-modal,.img-peek,.evo-pop,.hist-lightbox,' +
               'script,noscript,video,iframe');
    rmAll(clone, '[id]');
    lensView.style.left = '0px';
    lensView.style.top = '0px';
    lensView.style.transform = 'none';
    lensView.style.width = Math.round(sr.width) + 'px';
    lensView.innerHTML = '';
    lensView.appendChild(clone);
    lensShiftX = 0;
    var ow = src.querySelector('.wrap'), mw = clone.querySelector('.wrap');
    if (ow && mw){
      var vr = lensView.getBoundingClientRect();
      lensShiftX = (mw.getBoundingClientRect().left - vr.left) -
                   (ow.getBoundingClientRect().left - sr.left);
    }
    lensReady = true;
  }
  function lensAt(){
    if (!lensReady) return;
    var lw = lens.offsetWidth, lh = lens.offsetHeight;
    var innerX = lens.clientWidth / 2, innerY = lens.clientHeight / 2;
    var mx = lastX > 0 ? lastX : Math.round(window.innerWidth / 2);
    var my = lastY > 0 ? lastY : Math.round(window.innerHeight / 2);

    // 透镜中心对准鼠标，鼠标移动时窗口与放大区域一起移动（贴边时自动收进视口）
    var lx = clamp(mx - lw / 2, 8, Math.max(8, window.innerWidth - lw - 8));
    var ly = clamp(my - lh / 2, 8, Math.max(8, window.innerHeight - lh - 8));
    lens.style.left = Math.round(lx) + 'px';
    lens.style.top  = Math.round(ly) + 'px';

    // 以鼠标所在文档点为锚点：1:1 时与原页面逐像素对齐，放大时从中心向四周扩展
    var docX = lx + innerX + (window.scrollX || 0);
    var docY = ly + innerY + (window.scrollY || 0);
    var localX = docX - lensSrcLeft + lensShiftX;
    var localY = docY - lensSrcTop;
    lensView.style.left = Math.round(innerX - localX) + 'px';
    lensView.style.top  = Math.round(innerY - localY) + 'px';
    lensView.style.transformOrigin = Math.round(localX) + 'px ' + Math.round(localY) + 'px';
    lensView.style.transform = 'scale(' + zoom() + ')';
  }
  function zoomStep(delta){
    var next = clamp(zoomIdx + delta, 0, ZOOMS.length - 1);
    if (next !== zoomIdx){ zoomIdx = next; lensAt(); }
  }

  /* ---------- 页面缩放：整页 zoom，放大时收起左侧目录，不与浏览器缩放联动 ---------- */
  function scaleInk(ratio){
    strokes.forEach(function(s){
      s.pts.forEach(function(p){ p.x *= ratio; p.y *= ratio; });
    });
  }
  function updateSidebarForZoom(pct){
    var side = document.getElementById('side');
    var mask = document.getElementById('sideMask');
    if (pct > 100){
      document.body.classList.add('page-zoom-collapsed');
      if (side) side.classList.remove('open');
      if (mask) mask.classList.remove('on');
      document.body.classList.remove('side-open');
      document.body.style.overflow = '';
    } else {
      document.body.classList.remove('page-zoom-collapsed');
    }
  }
  function setPageZoom(next){
    var pct = clamp(Math.round(next / 10) * 10, 50, 200);
    if (pct === pageZoom) return;
    var ratio = pct / pageZoom;
    pageZoom = pct;
    if (Math.abs(ratio - 1) > 0.0001) scaleInk(ratio);
    document.documentElement.style.zoom = String(pct / 100);
    zoomVal.textContent = String(pct);
    updateSidebarForZoom(pct);
    redraw();
    if (mode === 'zoom'){
      lensReady = false;
      buildLensSource();
      lensAt();
    }
  }

  /* ---------- 模式切换 ---------- */
  function updatePenIcon(){
    penIcon.innerHTML = penKind === 'highlighter'
      ? svg('highlighter', '#2B3440')
      : svg('pen', '#3b4654');
  }
  function setMode(next){
    closeMenu();
    mode = next;
    Array.prototype.forEach.call(bar.querySelectorAll('[data-ann-tool]'), function(b){
      b.classList.toggle('on', b.getAttribute('data-ann-tool') === next);
    });
    canvas.classList.toggle('live', next === 'pen' || next === 'eraser');
    canvas.classList.toggle('eraser-live', next === 'eraser');

    var zooming = (next === 'zoom');
    var lasing = (next === 'laser');
    document.body.classList.toggle('ann-zoom-active', zooming);
    document.body.classList.toggle('ann-laser-active', lasing);
    laserDot.classList.toggle('on', lasing);
    if (lasing){
      laserDot.style.left = Math.round(lastX || window.innerWidth/2) + 'px';
      laserDot.style.top  = Math.round(lastY || window.innerHeight/2) + 'px';
    }
    lens.classList.toggle('on', zooming);
    if (zooming){
      zoomIdx = 0;                       // 点击后先不放大，保持 1:1
      lensReady = false;
      buildLensSource();
      lensAt();
    }
    if (next === 'pen' || next === 'highlighter') updatePenIcon();
  }

  /* ---------- 事件 ---------- */
  function bind(){
    penBtn.addEventListener('click', function(e){ e.stopPropagation(); toggleMenu(); });

    Array.prototype.forEach.call(bar.querySelectorAll('[data-zoom-step]'), function(b){
      b.addEventListener('click', function(e){
        e.stopPropagation();
        setPageZoom(pageZoom + parseInt(b.getAttribute('data-zoom-step'), 10) * 10);
      });
    });

    Array.prototype.forEach.call(bar.querySelectorAll('[data-ann-tool]'), function(b){
      if (b === penBtn) return;
      b.addEventListener('click', function(e){
        e.stopPropagation();
        var tool = b.getAttribute('data-ann-tool');
        if (tool === 'video') return;
        setMode(mode === tool ? 'browse' : tool);
      });
    });

    Array.prototype.forEach.call(penMenu.querySelectorAll('[data-item]'), function(row){
      row.addEventListener('click', function(e){
        e.stopPropagation();
        var item = row.getAttribute('data-item');
        if (item === 'laser') setMode('laser');
        else if (item === 'pen'){ penKind = 'pen'; setMode('pen'); }
        else if (item === 'highlighter'){ penKind = 'highlighter'; setMode('pen'); }
        else if (item === 'eraser') setMode('eraser');
        else if (item === 'clear'){ clearInk(); closeMenu(); }
      });
    });
    Array.prototype.forEach.call(penMenu.querySelectorAll('[data-color]'), function(s){
      s.addEventListener('click', function(e){
        e.stopPropagation();
        color = s.getAttribute('data-color');
        Array.prototype.forEach.call(penMenu.querySelectorAll('[data-color]'), function(x){
          x.classList.toggle('on', x === s);
        });
        if (mode !== 'pen') setMode('pen');
        else updatePenIcon();
      });
    });

    canvas.addEventListener('pointerdown', onDown);
    canvas.addEventListener('pointermove', onMove);
    canvas.addEventListener('pointerup', onUp);
    canvas.addEventListener('pointercancel', onUp);

    document.addEventListener('mousemove', function(e){
      lastX = e.clientX; lastY = e.clientY;
      if (mode === 'laser'){
        laserDot.style.left = Math.round(lastX) + 'px';
        laserDot.style.top  = Math.round(lastY) + 'px';
      } else if (mode === 'zoom'){
        lensAt();
      }
    });

    // 放大镜：单击放大、右键退出；不触发页面链接
    document.addEventListener('click', function(e){
      if (menuOpen && !(e.target && e.target.closest && e.target.closest('.ann-bar'))) closeMenu();
      if (mode !== 'zoom') return;
      if (e.target && e.target.closest && e.target.closest('.ann-bar')) return;
      lastX = e.clientX; lastY = e.clientY;
      e.preventDefault();
      e.stopPropagation();
      zoomStep(1);
    }, true);

    document.addEventListener('contextmenu', function(e){
      if (mode !== 'zoom') return;
      if (e.target && e.target.closest && e.target.closest('.ann-bar')) return;
      e.preventDefault();
      e.stopPropagation();
      setMode('browse');
    }, true);

    document.addEventListener('wheel', function(e){
      if (mode !== 'zoom') return;
      if (e.target && e.target.closest && e.target.closest('.ann-bar')) return;
      lastX = e.clientX; lastY = e.clientY;
      e.preventDefault();
      zoomStep(e.deltaY < 0 ? 1 : -1);
    }, { passive:false, capture:true });

    document.addEventListener('keydown', function(e){
      var tag = (e.target && e.target.tagName || '').toUpperCase();
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      if (e.key === 'Escape'){
        if (closeMenu()) return;
        if (mode !== 'browse'){ setMode('browse'); e.preventDefault(); }
        return;
      }
      var modal = document.getElementById('vidModal');
      if (modal && !modal.hidden) return;
      var k = (e.key || '').toLowerCase();
      if (k === 'b'){ penKind = 'pen'; setMode('pen'); e.preventDefault(); }
      else if (k === 'h'){ penKind = 'highlighter'; setMode('pen'); e.preventDefault(); }
      else if (k === 'e'){ setMode('eraser'); e.preventDefault(); }
      else if (k === 'c'){ clearInk(); e.preventDefault(); }
      else if (k === 'l'){ setMode('laser'); e.preventDefault(); }
      else if (k === 'z'){ setMode(mode === 'zoom' ? 'browse' : 'zoom'); e.preventDefault(); }
    });

    window.addEventListener('resize', function(){
      fit();
      if (mode === 'zoom') lensAt();
    });
    window.addEventListener('scroll', function(){
      redraw();
      if (mode === 'zoom') lensAt();
    }, true);
  }

  function init(){
    build();
    updatePenIcon();
    updateInkActions();
    fit();
    bind();
  }
  if (document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
