/* ============================================================
   操作系统的发展与分类 · 交互式动画演示（原生 JS，无依赖）
   演进：手工操作 → 单道批处理 → 多道批处理 → 分时系统 → 实时系统
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var STAGES = [
    {
      name: '手工操作', year: '1940 年代', util: 5, cpu: [3, 2, 95],
      inter: '无', multi: '1 道', typ: '人工直接操作',
      badges: [['独占整机', 1], ['CPU 空闲多', 1], ['无交互', 1]],
      desc: '用户轮流独占整机：手工装卡片或纸带、运行、再手工取走结果。CPU 大量时间消耗在等待人的动作上，利用率极低，形成突出的"人机矛盾"。',
      driver: '人工操作太慢，CPU 长期空闲 → 用脱机输入输出与作业自动转接减少人工干预，催生单道批处理系统'
    },
    {
      name: '单道批处理', year: '1950 年代', util: 20, cpu: [18, 7, 75],
      inter: '无', multi: '1 道', typ: '自动串行处理',
      badges: [['自动转接', 0], ['单道', 1], ['无交互', 1]],
      desc: '把一批作业预先输入磁带，由监督程序自动逐个装入、运行、输出。人工干预大幅减少；但内存中始终只有一道作业，该作业进行 I/O 时 CPU 仍然空闲。',
      driver: '单道作业时 I/O 期间 CPU 空闲、资源利用率低 → 让多道程序同时驻留内存，一道阻塞时另一道使用 CPU'
    },
    {
      name: '多道批处理', year: '1960 年代', util: 65, cpu: [55, 15, 30],
      inter: '无', multi: '多道', typ: '成批处理',
      badges: [['多道并发', 0], ['利用率高', 0], ['无交互', 1]],
      desc: '多道程序同时进入内存、共享 CPU 与外设。一道程序因 I/O 阻塞时，调度另一道运行；宏观上并行、微观上串行，CPU 与设备利用率显著提高。缺点是无法与用户交互、作业周转时间长。',
      driver: '成批处理不能与用户交互、作业周转长 → 引入时间片轮转，让每个终端用户都获得及时响应'
    },
    {
      name: '分时系统', year: '1960 年代末', util: 55, cpu: [45, 15, 40],
      inter: '强（秒级）', multi: '多道', typ: '多终端交互',
      badges: [['时间片轮转', 0], ['秒级响应', 0], ['多路独立', 0]],
      desc: '一台主机连接多个终端，CPU 时间被划分为很短的时间片，轮流服务各用户。每个用户都感觉自己独占机器，具有多路性、独立性、及时性与交互性；响应时间为秒级。',
      driver: '分时只能保证"较快响应"，无法保证严格截止时间 → 引入实时系统，按截止时间调度并把可靠性放在首位'
    },
    {
      name: '实时系统', year: '1970 年代起', util: 70, cpu: [55, 25, 20],
      inter: '极强（毫秒/微秒级）', multi: '多道', typ: '及时可靠响应',
      badges: [['截止时间保证', 0], ['高可靠', 0], ['硬/软实时', 0]],
      desc: '系统能及时响应外部事件，并在规定截止时间内完成处理，分为硬实时与软实时。广泛用于工业控制、航空航天与嵌入式系统，可靠性是第一要求。',
      driver: '此后随着网络与多机系统发展，进一步形成网络操作系统与分布式操作系统'
    }
  ];

  var steps = [], idx = 0, timer = null, speed = 1;
  var el = {
    stageTitle: $('stageTitle'), clock: $('clock'),
    evoTrack: $('evoTrack'), evoName: $('evoName'), evoYear: $('evoYear'), evoDesc: $('evoDesc'), evoBadges: $('evoBadges'),
    metricGrid: $('metricGrid'), cpuBar: $('cpuBar'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    stepDesc: $('stepDesc'), statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  /* 生成演进快照：每个阶段前插入一个"演进动力"过渡步 */
  function simulate() {
    var snaps = [];
    STAGES.forEach(function (s, i) {
      if (i > 0) {
        var p = STAGES[i - 1];
        snaps.push({
          stage: i, mid: true, name: '演进动力', year: p.year + ' → ' + s.year,
          desc: '演进动力：' + p.driver,
          badges: [['待解决问题', 1], [p.name, 1], ['→ ' + s.name, 0]],
          cpu: p.cpu.slice(), util: p.util, inter: p.inter, multi: p.multi, typ: p.typ,
          note: '即将进入：' + s.name
        });
      }
      snaps.push({
        stage: i, mid: false, name: s.name, year: s.year, desc: s.desc,
        badges: s.badges.slice(), cpu: s.cpu.slice(), util: s.util,
        inter: s.inter, multi: s.multi, typ: s.typ, note: s.driver
      });
    });
    return snaps;
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.stageTitle.textContent = '演进阶段：' + (s.mid ? '过渡到 ' + STAGES[s.stage].name : STAGES[s.stage].name);
    el.clock.textContent = s.stage + 1;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.stage + 1;
    el.timeTotal.textContent = STAGES.length;
    el.stepDesc.textContent = s.desc;

    el.evoTrack.innerHTML = STAGES.map(function (st, i) {
      var cls = i < s.stage ? ' done' : (i === s.stage ? (s.mid ? ' mid' : ' now') : '');
      return '<div class="e-node' + cls + '" data-idx="' + i + '" title="跳转到 ' + st.name + '">' +
        '<div class="e-dot">' + (i + 1) + '</div><div class="e-name">' + st.name + '</div><div class="e-year">' + st.year + '</div></div>';
    }).join('');
    el.evoName.textContent = s.name;
    el.evoYear.textContent = s.year;
    el.evoDesc.textContent = s.desc;
    el.evoBadges.innerHTML = s.badges.map(function (b) {
      return '<span class="e-badge' + (b[1] ? ' warn' : '') + '">' + b[0] + '</span>';
    }).join('');

    var mets = [
      ['CPU 利用率', s.util + '%', '非空闲时间占比'],
      ['交互性', s.inter, '响应能力'],
      ['多道程序数', s.multi, '内存同时驻留'],
      ['典型形态', s.typ, '该阶段代表特征']
    ];
    el.metricGrid.innerHTML = mets.map(function (m) {
      return '<div class="e-m"><div class="e-m-k">' + m[0] + '</div><div class="e-m-v">' + m[1] +
        '</div><div class="e-m-d">' + m[2] + '</div></div>';
    }).join('');

    var u = s.cpu[0], k = s.cpu[1], z = s.cpu[2];
    el.cpuBar.innerHTML =
      '<div class="e-cseg e-user" style="width:' + u + '%" title="用户程序 ' + u + '%">' + (u >= 12 ? '用户 ' + u + '%' : '') + '</div>' +
      '<div class="e-cseg e-sys" style="width:' + k + '%" title="系统管理 ' + k + '%">' + (k >= 10 ? '系统 ' + k + '%' : '') + '</div>' +
      '<div class="e-cseg e-idle" style="width:' + z + '%" title="空闲 ' + z + '%">' + (z >= 12 ? '空闲 ' + z + '%' : '') + '</div>';

    el.statBody.innerHTML =
      '<tr><td>CPU 利用率</td><td>' + s.util + '%</td><td>用户程序 ' + u + '% + 系统开销 ' + k + '%，空闲 ' + z + '%</td></tr>' +
      '<tr><td>交互性</td><td>' + s.inter + '</td><td>用户获得响应的速度</td></tr>' +
      '<tr><td>多道程序数</td><td>' + s.multi + '</td><td>内存中同时驻留的作业数</td></tr>' +
      '<tr><td>工作方式</td><td>' + s.typ + '</td><td>该阶段的典型运行形态</td></tr>' +
      '<tr><td>' + (s.mid ? '演进方向' : '关键瓶颈 / 动力') + '</td><td>' + (s.mid ? STAGES[s.stage].name : '推动下一阶段') + '</td><td>' + s.note + '</td></tr>';

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function firstIndexOfStage(stage) {
    for (var i = 0; i < steps.length; i++) if (steps[i].stage === stage && !steps[i].mid) return i;
    return 0;
  }

  function stop() { if (timer) { clearInterval(timer); timer = null; } el.btnPlay.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= steps.length - 1) idx = 0;
    el.btnPlay.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= steps.length - 1) { stop(); return; }
      idx++; render();
    }, 900 / speed);
  }

  el.evoTrack.addEventListener('click', function (e) {
    var node = e.target.closest ? e.target.closest('.e-node') : null;
    if (!node) return;
    stop(); idx = firstIndexOfStage(parseInt(node.dataset.idx, 10)); render();
  });
  el.btnPlay.addEventListener('click', play);
  el.btnPrev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.btnNext.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.btnReset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  steps = simulate();
  render();
})();
