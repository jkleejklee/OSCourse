/* ============================================================
   目录检索与链接 · 交互式动画演示
   绝对路径 / 相对路径逐层解析；硬链接 / 软链接行为差异
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;

  var $ = function (id) { return document.getElementById(id); };
  var LABEL = {
    abs: '绝对路径检索 Absolute Path',
    rel: '相对路径检索 Relative Path',
    hard: '硬链接 Hard Link',
    soft: '软链接 Soft Link'
  };
  var SEARCH = {
    abs: { cwd: '/', comp: ['home', 'user', 'file.txt'], path: '/home/user/file.txt' },
    rel: { cwd: '/home/user', comp: ['..', 'user', 'file.txt'], path: '../user/file.txt' }
  };
  var BASE_NODES = [
    { id: 'root', name: '/', path: '/', depth: 0, inode: 1, type: 'dir' },
    { id: 'bin', name: 'bin', path: '/bin', depth: 1, inode: 2, type: 'dir' },
    { id: 'ls', name: 'ls', path: '/bin/ls', depth: 2, inode: 5, type: 'file' },
    { id: 'home', name: 'home', path: '/home', depth: 1, inode: 3, type: 'dir' },
    { id: 'user', name: 'user', path: '/home/user', depth: 2, inode: 6, type: 'dir' },
    { id: 'file', name: 'file.txt', path: '/home/user/file.txt', depth: 3, inode: 9, type: 'file' },
    { id: 'etc', name: 'etc', path: '/etc', depth: 1, inode: 4, type: 'dir' },
    { id: 'conf', name: 'conf', path: '/etc/conf', depth: 2, inode: 7, type: 'file' }
  ];
  var ENTRIES = {
    '/': [{ name: 'bin', inode: 2, type: 'dir' }, { name: 'home', inode: 3, type: 'dir' }, { name: 'etc', inode: 4, type: 'dir' }],
    '/bin': [{ name: '.', inode: 2, type: 'dir' }, { name: '..', inode: 1, type: 'dir' }, { name: 'ls', inode: 5, type: 'file' }],
    '/home': [{ name: '.', inode: 3, type: 'dir' }, { name: '..', inode: 1, type: 'dir' }, { name: 'user', inode: 6, type: 'dir' }],
    '/home/user': [{ name: '.', inode: 6, type: 'dir' }, { name: '..', inode: 3, type: 'dir' }, { name: 'file.txt', inode: 9, type: 'file' }],
    '/etc': [{ name: '.', inode: 4, type: 'dir' }, { name: '..', inode: 1, type: 'dir' }, { name: 'conf', inode: 7, type: 'file' }]
  };
  var BASE_INODES = [
    { no: 1, type: '目录', ref: 1, data: '目录项表', label: '/' },
    { no: 2, type: '目录', ref: 1, data: '目录项表', label: '/bin' },
    { no: 3, type: '目录', ref: 1, data: '目录项表', label: '/home' },
    { no: 4, type: '目录', ref: 1, data: '目录项表', label: '/etc' },
    { no: 5, type: '普通文件', ref: 1, data: '块 12', label: '/bin/ls' },
    { no: 6, type: '目录', ref: 1, data: '目录项表', label: '/home/user' },
    { no: 7, type: '普通文件', ref: 1, data: '块 20', label: '/etc/conf' },
    { no: 9, type: '普通文件', ref: 1, data: '块 35, 36', label: '/home/user/file.txt' }
  ];

  var mode = 'abs', steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    demoName: $('demoName'), curDirLabel: $('curDirLabel'),
    treeBox: $('treeBox'), inodeBox: $('inodeBox'), entryBox: $('entryBox'),
    pathBox: $('pathBox'), linkBox: $('linkBox'), refCount: $('refCount'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), stepDesc: $('stepDesc'),
    statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function cp(o) { var r = {}; for (var k in o) r[k] = o[k]; return r; }
  function parentOf(p) { if (p === '/') return '/'; var i = p.lastIndexOf('/'); return i === 0 ? '/' : p.slice(0, i); }
  function entriesOf(p) { return (ENTRIES[p] || []).map(function (e) { return { name: e.name, inode: e.inode, type: e.type, state: '' }; }); }

  // ---------- 模拟：路径检索 ----------
  function searchSteps(key) {
    var cfg = SEARCH[key], snaps = [];
    var nodeState = {}, inodeState = {};
    var progress = cfg.comp.map(function (n) { return { name: n, state: 'wait' }; });

    function build(extraNodes, extraInodes, o) {
      var nodes = extraNodes.concat(BASE_NODES).map(function (n) {
        var x = cp(n); x.state = nodeState[n.id] || ''; return x;
      });
      var inodes = extraInodes.concat(BASE_INODES).map(function (n) {
        var x = cp(n); x.state = inodeState[n.no] || ''; return x;
      });
      snaps.push({
        desc: o.desc, mode: key, phase: o.phase,
        nodes: nodes, inodes: inodes,
        entries: o.entries, curDir: o.curDir,
        progress: progress.map(function (p) { return { name: p.name, state: p.state }; }),
        pathLabel: cfg.path, curNode: o.curNode || null,
        targetInode: o.targetInode || null, link: null,
        refText: o.refText || '—'
      });
    }
    function nodeByPath(p) {
      var found = null;
      BASE_NODES.forEach(function (n) { if (n.path === p) found = n; });
      return found;
    }
    function inodeOfPath(p) { var n = nodeByPath(p); return n ? n.inode : null; }

    var cwdNode = nodeByPath(cfg.cwd);
    if (cwdNode) nodeState[cwdNode.id] = 'cwd';
    if (inodeOfPath(cfg.cwd)) inodeState[inodeOfPath(cfg.cwd)] = 'hi';
    build([], [], {
      desc: '从' + (key === 'abs' ? '根目录 /' : '当前工作目录 ' + cfg.cwd) + '开始解析路径 ' + cfg.path + '。逐层读取目录项，匹配下一级名字。',
      phase: '开始', entries: entriesOf(cfg.cwd), curDir: cfg.cwd,
      curNode: cwdNode ? cwdNode.id : null, targetInode: inodeOfPath(cfg.cwd),
      refText: '—'
    });

    var cur = cfg.cwd;
    for (var k = 0; k < cfg.comp.length; k++) {
      var comp = cfg.comp[k];
      var ent = null;
      ENTRIES[cur].forEach(function (e) { if (e.name === comp) ent = e; });
      var childPath;
      if (comp === '..') childPath = parentOf(cur);
      else if (comp === '.') childPath = cur;
      else childPath = (cur === '/' ? '/' + comp : cur + '/' + comp);

      progress[k].state = 'active';
      var en = ENTRIES[cur].map(function (e) {
        return { name: e.name, inode: e.inode, type: e.type, state: e.name === comp ? 'match' : '' };
      });
      Object.keys(nodeState).forEach(function (id) { if (nodeState[id] === 'active') nodeState[id] = 'visited'; });
      Object.keys(inodeState).forEach(function (no) { if (inodeState[no] === 'hi') inodeState[no] = ''; });
      var childNode = nodeByPath(childPath);
      if (childNode) nodeState[childNode.id] = 'active';
      var pn = nodeByPath(cur);
      if (pn && pn.id !== (childNode && childNode.id)) nodeState[pn.id] = 'cwd';
      inodeState[ent.inode] = 'hi';

      build([], [], {
        desc: '在目录 ' + cur + ' 的目录项中查找“' + comp + '”：匹配成功，得到 inode ' + ent.inode +
          '（' + (ent.type === 'dir' ? '目录' : '普通文件') + '），再进入下一级。',
        phase: '逐层匹配', entries: en, curDir: cur,
        curNode: childNode ? childNode.id : (pn ? pn.id : null),
        targetInode: ent.inode, refText: '—'
      });

      progress[k].state = 'done';
      if (childNode) nodeState[childNode.id] = 'visited';
      cur = childPath;
    }
    var finalNode = nodeByPath(cfg.path);
    var finalIno = inodeOfPath(cfg.path) || 9;
    if (finalNode) nodeState[finalNode.id] = 'found';
    inodeState[finalIno] = 'hi';
    build([], [], {
      desc: '路径解析完成：' + cfg.path + ' 对应 inode ' + finalIno + '，系统据此找到文件的 i 结点和数据块，路径检索结束。',
      phase: '完成', entries: entriesOf(cur), curDir: cur,
      curNode: finalNode ? finalNode.id : null, targetInode: finalIno, refText: '—'
    });
    return snaps;
  }

  // ---------- 模拟：链接行为 ----------
  function linkSteps(key) {
    var snaps = [], extraNodes = [], extraInodes = [], nodeState = {}, inodeState = {};
    var userEnt = entriesOf('/home/user');
    var bakNode = { id: 'bak', name: 'file.bak', path: '/home/user/file.bak', depth: 3, inode: 9, type: 'file' };
    var linkNode = { id: 'link', name: 'link.txt', path: '/home/user/link.txt', depth: 3, inode: 10, type: 'link' };
    var linkInode = { no: 10, type: '符号链接', ref: 1, data: '→/home/user/file.txt', label: 'link.txt' };

    function setEntState(name, st) {
      userEnt.forEach(function (e) { if (e.name === name) e.state = st; });
    }
    function push(desc, o) {
      pushRef(o.refNo || 9, o.refVal);
      var nodes = extraNodes.concat(BASE_NODES).map(function (n) {
        var x = cp(n); x.state = nodeState[n.id] || ''; return x;
      });
      var inodes = extraInodes.concat(BASE_INODES).map(function (n) {
        var x = cp(n); x.state = inodeState[n.no] || ''; return x;
      });
      snaps.push({
        desc: desc, mode: key, phase: o.phase,
        nodes: nodes, inodes: inodes,
        entries: userEnt.map(function (e) { return { name: e.name, inode: e.inode, type: e.type, state: e.state }; }),
        curDir: '/home/user',
        progress: [], pathLabel: o.pathLabel || '', curNode: o.curNode || null,
        targetInode: o.targetInode || null, link: o.link || null,
        refText: String(o.refVal)
      });
    }
    function pushRef(no, val) {
      var arr = extraInodes.concat(BASE_INODES);
      arr.forEach(function (n) { if (n.no === no) n.ref = val; });
    }

    push('初始：目录项 /home/user/file.txt 指向 inode 9，普通文件的引用计数为 1，数据块为 35、36。', {
      phase: '初始', curNode: 'file', targetInode: 9, refVal: 1
    });

    if (key === 'hard') {
      extraNodes.push(bakNode);
      userEnt.push({ name: 'file.bak', inode: 9, type: 'file', state: 'new' });
      nodeState['bak'] = 'new'; inodeState[9] = 'hi';
      push('创建硬链接 file.bak：新目录项直接指向同一个 inode 9，引用计数 1 → 2。不新建 inode，也不复制数据块。', {
        phase: '建立链接', curNode: 'bak', targetInode: 9, refVal: 2
      });
      nodeState['file'] = 'del'; setEntState('file.txt', 'del'); inodeState[9] = 'hi';
      push('删除原文件名 file.txt：仅删除这一条目录项，引用计数 2 → 1。inode 9 与数据块仍被 file.bak 引用，文件并未被删除。', {
        phase: '删除原名', curNode: 'bak', targetInode: 9, refVal: 1
      });
      nodeState['bak'] = 'found'; setEntState('file.bak', 'match'); inodeState[9] = 'hi';
      push('通过 file.bak 访问：目录项直接定位到 inode 9，读出数据块 35、36，文件内容完好无损。', {
        phase: '访问链接', curNode: 'bak', targetInode: 9, refVal: 1
      });
      nodeState['bak'] = 'del'; setEntState('file.bak', 'del'); inodeState[9] = 'dead';
      push('删除 file.bak：引用计数 1 → 0，系统回收 inode 9 与数据块，文件内容才真正被删除。', {
        phase: '彻底删除', curNode: 'bak', targetInode: 9, refVal: 0
      });
    } else {
      extraNodes.push(linkNode);
      extraInodes.push(linkInode);
      userEnt.push({ name: 'link.txt', inode: 10, type: 'link', state: 'new' });
      nodeState['link'] = 'new'; inodeState[10] = 'hi';
      push('创建软链接 link.txt：新建一个 inode 10（符号链接），其数据块中只保存路径字符串 /home/user/file.txt，并不指向 inode 9。', {
        phase: '建立链接', curNode: 'link', targetInode: 10, refVal: 1
      });
      nodeState['link'] = 'active'; inodeState[10] = 'hi'; inodeState[9] = 'hi';
      push('访问 link.txt：先读 inode 10 取出路径字符串，再按该路径从根目录逐层查找，最终找到 inode 9 —— 访问成功。', {
        phase: '访问链接', curNode: 'link', targetInode: 10, refVal: 1,
        pathLabel: 'link.txt → /home/user/file.txt → inode 9',
        link: { status: 'valid', text: '链接有效：路径能解析到目标文件' }
      });
      nodeState['file'] = 'del'; setEntState('file.txt', 'del'); inodeState[9] = 'dead';
      push('删除原文件 file.txt：inode 9 引用计数归零被回收，目录项消失。link.txt 仍在，但它保存的路径已找不到目标 —— 形成悬空链接。', {
        phase: '删除原文件', curNode: 'link', targetInode: 10, refVal: 0,
        pathLabel: '/home/user/file.txt ✗ 不存在',
        link: { status: 'dangling', text: '悬空链接：链接自身存在，但指向路径已失效' }
      });
      nodeState['link'] = 'err'; inodeState[10] = 'hi';
      push('再次访问 link.txt：读出路径 /home/user/file.txt，逐层查找失败，返回“文件不存在”错误 —— 这就是悬空指针。', {
        phase: '访问失败', curNode: 'link', targetInode: 10, refVal: 0,
        pathLabel: 'link.txt → /home/user/file.txt → 查找失败',
        link: { status: 'dangling', text: '访问返回错误：No such file or directory' }
      });
      nodeState['link'] = 'del'; setEntState('link.txt', 'del'); inodeState[10] = 'dead';
      push('删除软链接本身：只回收 inode 10 及其数据块即可。若目标文件仍存在，删除软链接不会对其产生任何影响。', {
        phase: '删除链接', curNode: 'link', targetInode: 10, refVal: 0,
        link: { status: 'none', text: '软链接已删除' }
      });
    }
    return snaps;
  }

  // ---------- 渲染 ----------
  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.demoName.textContent = LABEL[mode];
    el.curDirLabel.textContent = s.curDir;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.stepDesc.textContent = s.desc;
    el.refCount.textContent = s.refText;

    // 目录树
    el.treeBox.innerHTML = s.nodes.map(function (n) {
      var badge = n.type === 'dir' ? '目' : (n.type === 'link' ? '链' : '文');
      return '<div class="f2-node ' + n.type + ' ' + (n.state || '') + '" style="padding-left:' + (8 + n.depth * 20) + 'px">' +
        '<span class="f2-badge ' + n.type + '">' + badge + '</span>' +
        '<span class="f2-nm">' + n.name + '</span>' +
        '<span class="f2-ino">inode ' + n.inode + '</span></div>';
    }).join('');

    // inode 节点
    el.inodeBox.innerHTML = s.inodes.map(function (n) {
      return '<div class="f2-inode ' + (n.state || '') + '">' +
        '<div class="f2-in-top"><b>inode ' + n.no + '</b><span>' + n.type + '</span></div>' +
        '<div class="f2-in-label">' + n.label + '</div>' +
        '<div class="f2-in-meta">引用计数 <b>' + n.ref + '</b> · ' + n.data + '</div></div>';
    }).join('');

    // 当前目录的目录项
    el.entryBox.innerHTML = '<div class="f2-subtitle">目录 ' + s.curDir + ' 的目录项</div>' +
      '<div class="f2-ent-wrap"><table class="f2-ent"><thead><tr><th>名字</th><th>inode</th><th>类型</th></tr></thead><tbody>' +
      s.entries.map(function (e) {
        var tag = e.type === 'dir' ? '目录' : (e.type === 'link' ? '符号链接' : '文件');
        return '<tr class="' + (e.state || '') + '"><td>' + e.name + '</td><td>' + e.inode + '</td><td>' + tag + '</td></tr>';
      }).join('') + '</tbody></table></div>';

    // 路径解析进度 / 链接状态
    if (s.progress.length) {
      el.pathBox.innerHTML = '<div class="f2-subtitle">路径解析：' + s.pathLabel + '</div>' +
        '<div class="f2-prog">' + s.progress.map(function (p, k) {
          return (k ? '<span class="f2-arrow">/</span>' : '') + '<span class="f2-seg ' + p.state + '">' + p.name + '</span>';
        }).join('') + '</div>';
    } else {
      el.pathBox.innerHTML = s.pathLabel
        ? '<div class="f2-subtitle">解析链</div><div class="f2-chain">' + s.pathLabel + '</div>'
        : '<div class="f2-subtitle">路径解析</div><div class="f2-muted">切换到路径检索模式查看逐层解析进度</div>';
    }

    if (s.link) {
      var cls = s.link.status === 'valid' ? 'ok' : (s.link.status === 'dangling' ? 'bad' : 'gone');
      el.linkBox.innerHTML = '<div class="f2-subtitle">链接状态</div><div class="f2-link ' + cls + '">' + s.link.text + '</div>';
    } else {
      el.linkBox.innerHTML = '<div class="f2-subtitle">链接状态</div><div class="f2-muted">当前为路径检索演示</div>';
    }

    var targetIno = s.targetInode || '—';
    var rows = [
      ['演示模式', LABEL[mode], '切换上方按钮查看其他演示'],
      ['当前目录', s.curDir, '路径解析的起点 / 链接所在目录'],
      ['目标 inode', String(targetIno), '目录项最终指向的 i 结点号'],
      ['引用计数', s.refText, '硬链接改变 inode 引用计数；软链接不改变目标计数'],
      ['链接状态', s.link ? s.link.text : '不涉及链接', '悬空链接：目标被删除后路径解析失败']
    ];
    el.statBody.innerHTML = rows.map(function (r) {
      return '<tr><td>' + r[0] + '</td><td><b>' + r[1] + '</b></td><td>' + r[2] + '</td></tr>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = (mode === 'abs' || mode === 'rel') ? searchSteps(mode) : linkSteps(mode);
    idx = 0;
    render();
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } el.btnPlay.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= steps.length - 1) idx = 0;
    el.btnPlay.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= steps.length - 1) { stop(); return; }
      idx++; render();
    }, 950 / speed);
  }

  // ---------- 事件 ----------
  document.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      mode = b.dataset.algo;
      stop(); rebuild();
    });
  });
  el.btnPlay.addEventListener('click', play);
  el.btnPrev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.btnNext.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.btnReset.addEventListener('click', function () { stop(); idx = 0; render(); });
  document.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
