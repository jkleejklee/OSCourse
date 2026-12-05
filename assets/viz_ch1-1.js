/* ============================================================
   操作系统的基本概念与特征 · 交互式动画演示（原生 JS，无依赖）
   四个视角：并发 / 共享 / 虚拟 / 异步
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var clone = function (o) { return JSON.parse(JSON.stringify(o)); };
  var C = { P1: '#5B8FF9', P2: '#5AD8A6', P3: '#F6BD16' };

  var mode = 'concur', alt = false, steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    stageTitle: $('stageTitle'), clock: $('clock'),
    stageConcur: $('stageConcur'), stageShare: $('stageShare'), stageVirt: $('stageVirt'), stageAsync: $('stageAsync'),
    concurMacro: $('concurMacro'), concurCpu: $('concurCpu'), concurGantt: $('concurGantt'), concurQueue: $('concurQueue'),
    sharePrinter: $('sharePrinter'), shareFile: $('shareFile'), shareProcs: $('shareProcs'), shareLog: $('shareLog'),
    virtSpaces: $('virtSpaces'), virtTables: $('virtTables'), virtFrames: $('virtFrames'), virtDisk: $('virtDisk'), virtAddr: $('virtAddr'),
    asyncCpu: $('asyncCpu'), asyncIo: $('asyncIo'), asyncEvent: $('asyncEvent'), asyncProcs: $('asyncProcs'), asyncTrack: $('asyncTrack'),
    btnAlt: $('btnAlt'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), timeCur: $('timeCur'), timeTotal: $('timeTotal'),
    stepDesc: $('stepDesc'), statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  var TITLE = {
    concur: '并发 · 单 CPU 多进程（微观交替、宏观同时）',
    share: '共享 · 互斥共享与同时共享',
    virt: '虚拟 · 私有虚存、页表映射与请求调页',
    async: '异步 · 中断驱动的走走停停（结果确定）'
  };

  /* ---------- ① 并发：单 CPU 时间片轮转 ---------- */
  function simulateConcur() {
    var ps = [
      { id: 'P1', need: 5, done: 0 },
      { id: 'P2', need: 4, done: 0 },
      { id: 'P3', need: 3, done: 0 }
    ];
    var q = 2, t = 0, ready = ['P1', 'P2', 'P3'], running = null, used = 0, segs = [], snaps = [], guard = 0;
    function get(id) { return ps.filter(function (p) { return p.id === id; })[0]; }
    function snap(desc) {
      snaps.push({
        t: t, desc: desc, running: running, ready: ready.slice(),
        procs: ps.map(function (p) { return { id: p.id, need: p.need, done: p.done, color: C[p.id] }; }),
        segs: segs.map(function (s) { return { pid: s.pid, start: s.start, end: s.end, color: s.color }; })
      });
    }
    snap('t=0：P1、P2、P3 均已就绪。单 CPU 上任一时刻只能有一个进程真正运行。');
    while (ps.some(function (p) { return p.done < p.need; }) && guard++ < 100) {
      if (!running) {
        if (!ready.length) break;
        running = ready.shift(); used = 0;
        segs.push({ pid: running, start: t, end: t, color: C[running] });
        snap('t=' + t + '：调度 ' + running + ' 占用 CPU，其余进程在就绪队列等待。');
      }
      var p = get(running);
      p.done++; t++; used++;
      segs[segs.length - 1].end = t;
      var finished = p.done >= p.need;
      var preempt = !finished && used >= q;
      if (finished) {
        snap('t=' + t + '：' + running + ' 完成（累计 ' + p.done + '/' + p.need + '）。从整段时间看，三个程序都推进了——这就是并发。');
        running = null;
        if (ready.length) {
          running = ready.shift(); used = 0;
          segs.push({ pid: running, start: t, end: t, color: C[running] });
          snap('t=' + t + '：切换到 ' + running + '。微观上轮流占用 CPU，宏观上多个程序同时推进。');
        }
      } else if (preempt) {
        ready.push(running);
        snap('t=' + t + '：' + running + ' 的时间片用完，排回队尾，让下一个就绪进程上 CPU。');
        running = null;
      } else {
        snap('t=' + t + '：' + running + ' 继续执行（已完成 ' + p.done + '/' + p.need + '）。');
      }
    }
    snap('全部进程完成：并发 = 同一时间间隔内多个程序都在运行；单 CPU 上通过交替执行实现。');
    return snaps;
  }

  /* ---------- ② 共享：互斥共享（打印机）+ 同时共享（只读文件） ---------- */
  function simulateShare() {
    var defs = [
      { id: 'P1', phases: [{ op: 'print', dur: 3 }, { op: 'read', dur: 2 }, { op: 'print', dur: 2 }] },
      { id: 'P2', phases: [{ op: 'read', dur: 3 }, { op: 'print', dur: 2 }] },
      { id: 'P3', phases: [{ op: 'print', dur: 2 }, { op: 'read', dur: 2 }] }
    ];
    var ps = defs.map(function (d) { return { id: d.id, phases: d.phases, idx: 0, rem: d.phases[0].dur, state: 'ready' }; });
    var printer = null, waitQ = [], readers = [], t = 0, logs = [], snaps = [], tickEv = [], guard = 0;
    function get(id) { return ps.filter(function (p) { return p.id === id; })[0]; }
    function log(txt) { logs.push({ t: t, txt: txt }); tickEv.push(txt); if (logs.length > 30) logs.shift(); }
    function advance(p) {
      p.idx++;
      if (p.idx >= p.phases.length) { p.state = 'done'; return; }
      p.rem = p.phases[p.idx].dur;
      p.state = 'ready';
    }
    function snap(override) {
      var holder = printer || '空闲';
      var waitTxt = waitQ.length ? waitQ.join('、') : '无';
      var readTxt = readers.length ? readers.join('、') : '无';
      var desc = override || ('t=' + t + '：打印机 = ' + holder + '（互斥资源），等待队列 = ' + waitTxt +
        '；同时读文件的进程 = ' + readTxt + '。' + (tickEv.length ? tickEv.join('；') : ''));
      snaps.push({
        t: t, desc: desc, printer: printer, waitQ: waitQ.slice(), readers: readers.slice(), logs: logs.slice(),
        procs: ps.map(function (p) { return { id: p.id, state: p.state, op: p.phases[p.idx] ? p.phases[p.idx].op : '—', rem: p.rem, color: C[p.id] }; })
      });
    }
    snap();
    while (ps.some(function (p) { return p.state !== 'done'; }) && guard++ < 100) {
      tickEv = [];
      // 1) 就绪进程提出资源请求
      ps.forEach(function (p) {
        if (p.state !== 'ready') return;
        var op = p.phases[p.idx].op;
        if (op === 'print') {
          if (printer === null && waitQ.length === 0) {
            printer = p.id; p.state = 'print'; log('打印机分配给 ' + p.id + '，互斥使用');
          } else {
            p.state = 'waitPr'; waitQ.push(p.id); log(p.id + ' 请求打印机，未获准，进入等待队列');
          }
        } else {
          p.state = 'read'; readers.push(p.id); log(p.id + ' 打开共享文件读取，允许多个进程同时读');
        }
      });
      // 2) 使用资源一个时间单位
      ps.forEach(function (p) {
        if (p.state !== 'print' && p.state !== 'read') return;
        p.rem--;
        if (p.rem <= 0) {
          if (p.state === 'print') { log(p.id + ' 打印完成，释放打印机'); printer = null; }
          else { log(p.id + ' 读取结束，关闭文件'); readers = readers.filter(function (x) { return x !== p.id; }); }
          advance(p);
        }
      });
      // 3) 释放后唤醒等待队列队首（互斥资源的分配）
      if (printer === null && waitQ.length) {
        var nid = waitQ.shift(), np = get(nid);
        printer = nid; np.state = 'print';
        log('打印机空闲，分配给等待队列队首 ' + nid);
      }
      t++;
      snap();
    }
    snap('共享小结：打印机一次只服务一个进程，属于互斥共享；只读文件可被多个进程同时读取，属于同时共享。');
    return snaps;
  }

  /* ---------- ③ 虚拟：私有虚存 + 页表 + 请求调页（FIFO 置换） ---------- */
  function simulateVirt() {
    var NF = 6, seq = [
      ['P1', 0], ['P2', 0], ['P1', 1], ['P2', 1], ['P1', 0], ['P1', 2],
      ['P2', 2], ['P2', 0], ['P1', 3], ['P2', 3], ['P1', 1], ['P2', 1]
    ];
    var table = { P1: {}, P2: {} }, frames = new Array(NF).fill(null), fifo = [];
    var hits = 0, misses = 0, snaps = [], t = 0;
    function diskPages() {
      var d = [];
      ['P1', 'P2'].forEach(function (pid) {
        for (var v = 0; v < 4; v++) if (table[pid][v] === undefined) d.push(pid + '.' + v);
      });
      return d;
    }
    seq.forEach(function (a) {
      var pid = a[0], vp = a[1], hit = false, frame = -1, evicted = null, disk = [];
      if (table[pid][vp] !== undefined) {
        hit = true; hits++; frame = table[pid][vp];
      } else {
        misses++;
        frame = frames.indexOf(null);
        if (frame === -1) {
          frame = fifo.shift(); evicted = frames[frame];
          var ep = evicted.split(':');
          delete table[ep[0]][parseInt(ep[1], 10)];
        }
        frames[frame] = pid + ':' + vp;
        table[pid][vp] = frame; fifo.push(frame);
      }
      t++;
      disk = diskPages();
      var desc = '第 ' + t + ' 次访问：' + pid + ' 的虚拟页 VP' + vp +
        (hit ? ' —— 页表命中，对应物理页框 F' + frame + '，无需访存调配。'
             : ' —— 缺页异常：' + (evicted ? 'FIFO 淘汰 F' + frame + ' 中的 ' + evicted + '，' : '分配空闲页框 F' + frame + '，') + '把该页从磁盘调入。');
      snaps.push({
        t: t, desc: desc, pid: pid, vp: vp, hit: hit, frame: frame, evicted: evicted,
        table: clone(table), frames: frames.slice(), disk: disk, hits: hits, misses: misses
      });
    });
    snaps[0].desc = '第 1 次访问：P1.VP0 不在内存，触发缺页，从磁盘调入 F0。每个进程都拥有 0~3 四个连续虚页。';
    return snaps;
  }

  /* ---------- ④ 异步：CPU / I/O 并发推进，中断唤醒 ---------- */
  function simulateAsync(altOrder) {
    var ps = [
      { id: 'P1', color: C.P1, phases: [{ op: 'cpu', dur: 2 }, { op: 'io', dur: 3 }, { op: 'cpu', dur: 2 }], idx: 0, rem: 2, state: 'ready' },
      { id: 'P2', color: C.P2, phases: [{ op: 'cpu', dur: 3 }, { op: 'io', dur: 2 }, { op: 'cpu', dur: 1 }], idx: 0, rem: 3, state: 'ready' }
    ];
    var order = altOrder ? ['P2', 'P1'] : ['P1', 'P2'];
    var cpu = null, io = null, ioQ = [], t = 0, snaps = [], track = [], guard = 0, events = [];
    function get(id) { return ps.filter(function (p) { return p.id === id; })[0]; }
    function totalDur(p) { return p.phases.reduce(function (a, x) { return a + x.dur; }, 0); }
    function doneDur(p) {
      var s = 0;
      for (var i = 0; i < p.idx; i++) s += p.phases[i].dur;
      if (p.state === 'run' || p.state === 'ready') s += (p.phases[p.idx].dur - p.rem);
      return s;
    }
    function advance(p) {
      p.idx++;
      if (p.idx >= p.phases.length) { p.state = 'done'; return; }
      p.rem = p.phases[p.idx].dur;
      if (p.phases[p.idx].op === 'io') {
        if (io === null) { io = p.id; p.state = 'io'; events.push(p.id + ' 请求 I/O，设备开始服务'); }
        else { p.state = 'block'; ioQ.push(p.id); events.push(p.id + ' 请求 I/O，进入阻塞队列'); }
      } else { p.state = 'ready'; events.push(p.id + ' 被中断唤醒，转为就绪'); }
    }
    while (ps.some(function (p) { return p.state !== 'done'; }) && guard++ < 60) {
      events = [];
      // CPU 执行一个单位
      if (cpu !== null) {
        var cp = get(cpu); cp.rem--;
        if (cp.rem <= 0) { events.push(cp.id + ' 一段 CPU 工作结束'); advance(cp); cpu = null; }
      }
      // I/O 设备推进一个单位；完成时以中断方式唤醒进程
      if (io !== null) {
        var ip = get(io); ip.rem--;
        if (ip.rem <= 0) {
          events.push(ip.id + ' 的 I/O 完成，发出中断请求'); advance(ip); io = null;
          if (ioQ.length) {
            var nid = ioQ.shift(); io = nid; get(nid).state = 'io';
            events.push('I/O 设备转而为 ' + nid + ' 服务');
          }
        }
      }
      // 调度就绪进程占用 CPU
      if (cpu === null) {
        for (var k = 0; k < order.length; k++) {
          var cand = get(order[k]);
          if (cand.state === 'ready') { cpu = cand.id; cand.state = 'run'; events.push('调度 ' + cand.id + ' 占用 CPU'); break; }
        }
      }
      t++;
      track.push(ps.map(function (p) { return p.state; }));
      snaps.push({
        t: t, desc: 't=' + t + '：CPU = ' + (cpu || '空闲') + '，I/O 设备 = ' + (io || '空闲') + '；' + (events.length ? events.join('；') : '按当前状态继续执行') + '。进程走走停停，但最终进度确定。',
        cpu: cpu, io: io, events: events.slice(),
        procs: ps.map(function (p) { return { id: p.id, color: p.color, state: p.state, rem: p.rem, prog: Math.round(doneDur(p) / totalDur(p) * 100), phase: p.idx + 1 }; }),
        track: track.map(function (r) { return r.slice(); })
      });
    }
    snaps[snaps.length - 1].desc += '（换一种调度次序再跑，时间线不同，但每个进程的总 CPU 与 I/O 工作量完全相同——这就是异步性。）';
    return snaps;
  }

  function simulate() {
    if (mode === 'concur') return simulateConcur();
    if (mode === 'share') return simulateShare();
    if (mode === 'virt') return simulateVirt();
    return simulateAsync(alt);
  }

  /* ---------- 渲染 ---------- */
  function renderConcur(s) {
    el.concurMacro.innerHTML = s.procs.map(function (p) {
      return '<div class="f-prog"><span class="f-badge' + (p.done >= p.need ? ' dim' : '') + '" style="background:' + p.color + '">' + p.id + '</span>' +
        '<span class="f-pname">' + p.id + '</span>' +
        '<div class="f-bar"><div class="f-fill" style="width:' + (p.done / p.need * 100) + '%;background:' + p.color + '"></div></div>' +
        '<span class="f-pct">' + p.done + '/' + p.need + '</span></div>';
    }).join('');
    if (s.running) {
      el.concurCpu.className = 'f-cpu busy';
      el.concurCpu.innerHTML = '正在运行：' + s.running;
    } else {
      el.concurCpu.className = 'f-cpu';
      el.concurCpu.textContent = 'CPU 空闲';
    }
    var maxT = steps[steps.length - 1].t || 1;
    el.concurGantt.innerHTML = s.segs.map(function (g) {
      var w = (g.end - g.start) / maxT * 100;
      return '<div class="f-gseg" style="width:' + w + '%;background:' + g.color + '" title="' + g.pid + ' [' + g.start + ',' + g.end + ']">' + g.pid + '</div>';
    }).join('') || '<div class="f-gseg idle" style="width:100%">空闲</div>';
    el.concurQueue.textContent = s.ready.length ? s.ready.join(' → ') : '空';
    el.statBody.innerHTML = s.procs.map(function (p) {
      var st = p.done >= p.need ? '已完成' : (s.running === p.id ? '占用 CPU' : '就绪等待');
      var note = p.done >= p.need ? '宏观上已完成' : (s.running === p.id ? '微观上此刻独占 CPU' : '随时可被调度');
      return '<tr><td>' + p.id + '</td><td>' + st + '</td><td>' + p.done + ' / ' + p.need + '</td><td>' + note + '</td></tr>';
    }).join('');
  }

  function renderShare(s) {
    var holder = s.printer;
    el.sharePrinter.className = 'f-res' + (holder ? ' hold' : (s.waitQ.length ? ' wait' : ''));
    el.sharePrinter.innerHTML = '<div class="f-res-title">打印机 · 互斥共享（临界资源）</div>' +
      '<div class="f-hint">同一时刻只允许一个进程使用</div>' +
      '<div style="margin-top:8px"><span class="f-tag' + (holder ? ' hot' : '') + '">持有者：' + (holder || '空闲') + '</span>' +
      s.waitQ.map(function (x) { return '<span class="f-tag">' + x + ' 等待</span>'; }).join('') + '</div>';
    el.shareFile.className = 'f-res' + (s.readers.length ? ' hold' : '');
    el.shareFile.innerHTML = '<div class="f-res-title">只读文件 · 同时共享</div>' +
      '<div class="f-hint">同一时刻允许多个进程同时读取</div>' +
      '<div style="margin-top:8px">' + (s.readers.length
        ? s.readers.map(function (x) { return '<span class="f-tag vhot">' + x + ' 正在读</span>'; }).join('')
        : '<span class="f-tag">当前无人访问</span>') + '</div>';
    var ST = { ready: '就绪/准备请求', waitPr: '等待打印机', print: '使用打印机', read: '读取共享文件', done: '已完成' };
    var SC = { ready: '', waitPr: 'wait', print: 'run', read: 'run', done: 'done' };
    el.shareProcs.innerHTML = s.procs.map(function (p) {
      return '<div class="f-pr"><b style="color:' + p.color + '">' + p.id + '</b> · 下一操作：' +
        (p.op === 'print' ? '打印' : p.op === 'read' ? '读文件' : '已结束') +
        '<div><span class="f-st ' + SC[p.state] + '">' + ST[p.state] + '</span></div></div>';
    }).join('');
    el.shareLog.innerHTML = s.logs.slice(-6).reverse().map(function (g) {
      return '<div><span class="lg">[t' + g.t + ']</span>' + g.txt + '</div>';
    }).join('') || '<div class="f-hint">等待开始……</div>';
    el.statBody.innerHTML = s.procs.map(function (p) {
      return '<tr><td>' + p.id + '</td><td>' + ST[p.state] + '</td><td>' + (p.op === 'print' ? '打印' : p.op === 'read' ? '读文件' : '—') +
        ' 余 ' + (p.state === 'done' ? 0 : p.rem) + '</td><td>' +
        (p.state === 'print' ? '临界区独占' : p.state === 'waitPr' ? '互斥等待' : p.state === 'read' ? '可与其他读进程并存' : '—') + '</td></tr>';
    }).join('') +
      '<tr><td>打印机</td><td>' + (holder ? '被 ' + holder + ' 占用' : '空闲') + '</td><td>等待 ' + s.waitQ.length + ' 个</td><td>互斥共享</td></tr>' +
      '<tr><td>只读文件</td><td>' + (s.readers.length ? s.readers.length + ' 个进程同读' : '空闲') + '</td><td>' + s.readers.join('、') + '</td><td>同时共享</td></tr>';
  }

  function renderVirt(s) {
    el.virtSpaces.innerHTML = ['P1', 'P2'].map(function (pid) {
      var pages = '';
      for (var v = 0; v < 4; v++) {
        var f = s.table[pid][v];
        var cls = s.pid === pid && s.vp === v ? (s.hit ? ' on' : ' miss') : '';
        pages += '<div class="f-vp' + cls + '">VP' + v + '<small>' + (f === undefined ? '磁盘' : '→F' + f) + '</small></div>';
      }
      var resident = Object.keys(s.table[pid]).length;
      return '<div class="f-vsp"><div class="f-vsp-h">' + pid + ' 的私有虚拟地址空间（4 页连续）· 已驻留 ' + resident + ' 页</div><div class="f-vpages">' + pages + '</div></div>';
    }).join('');
    var rows = [];
    ['P1', 'P2'].forEach(function (pid) {
      for (var v = 0; v < 4; v++) {
        if (s.table[pid][v] !== undefined) rows.push({ pid: pid, vp: v, f: s.table[pid][v] });
      }
    });
    el.virtTables.innerHTML = rows.map(function (r) {
      var cur = r.pid === s.pid && r.vp === s.vp;
      return '<div class="f-map' + (cur ? (s.hit ? ' hit' : ' miss') : '') + '">' + r.pid + '.VP' + r.vp +
        ' <span class="arw">→</span> 物理页框 F' + r.f + (cur ? (s.hit ? '（命中）' : '（刚调入）') : '') + '</div>';
    }).join('') || '<div class="f-hint">尚无驻留页</div>';
    el.virtFrames.innerHTML = s.frames.map(function (own, i) {
      var cls = i === s.frame ? ' on' : '';
      if (s.evicted && s.evicted.split(':')[1] == i) cls = ' evict';
      return '<div class="f-fr' + cls + '"><b>F' + i + '</b><span>' + (own || '空闲') + '</span></div>';
    }).join('');
    el.virtDisk.innerHTML = s.disk.map(function (d) {
      return '<span class="f-dk' + ((s.pid + '.' + s.vp) === d ? ' on' : '') + '">' + d + '</span>';
    }).join('') || '<span class="f-hint">全部页面都在内存</span>';
    el.virtAddr.textContent = '访问 ' + s.pid + '.VP' + s.vp + ' → ' +
      (s.hit ? '页表命中 → F' + s.frame + '（本进程以为自己独占连续的 4 页空间）'
             : '缺页 → ' + (s.evicted ? '淘汰 ' + s.evicted : '分配空闲页框') + ' → 从磁盘调入 F' + s.frame);
    el.statBody.innerHTML =
      '<tr><td>P1 虚存</td><td>4 个连续虚页</td><td>驻留 ' + Object.keys(s.table.P1).length + ' 页</td><td>逻辑上完整、独立</td></tr>' +
      '<tr><td>P2 虚存</td><td>4 个连续虚页</td><td>驻留 ' + Object.keys(s.table.P2).length + ' 页</td><td>与 P1 互不干扰</td></tr>' +
      '<tr><td>物理内存</td><td>6 个页框共享</td><td>已用 ' + s.frames.filter(function (x) { return x !== null; }).length + ' / 6</td><td>逻辑连续、物理离散</td></tr>' +
      '<tr><td>访问统计</td><td>第 ' + s.t + ' 次访问</td><td>命中 ' + s.hits + ' / 缺页 ' + s.misses + '</td><td>缺页时请求调页</td></tr>';
  }

  function renderAsync(s) {
    el.asyncCpu.textContent = s.cpu || '空闲';
    el.asyncCpu.className = 'f-abig' + (s.cpu ? ' act' : '');
    el.asyncIo.textContent = s.io ? (s.io + ' 正在 I/O') : '空闲';
    el.asyncIo.className = 'f-abig' + (s.io ? ' act' : '');
    el.asyncEvent.textContent = s.events.length ? s.events.join('；') : '—';
    var SN = { run: '运行（占用 CPU）', ready: '就绪（等待 CPU）', block: '阻塞（等待 I/O）', io: 'I/O 进行中', done: '已完成' };
    el.asyncProcs.innerHTML = s.procs.map(function (p) {
      return '<div class="f-aproc"><span class="nm" style="background:' + p.color + '">' + p.id + '</span>' +
        '<span style="width:118px;color:var(--ink-soft)">' + SN[p.state] + '</span>' +
        '<div class="mini"><i style="width:' + p.prog + '%"></i></div>' +
        '<span class="lb">总进度 ' + p.prog + '%</span></div>';
    }).join('');
    el.asyncTrack.innerHTML = s.procs.map(function (p, row) {
      var cells = s.track.map(function (r) {
        var st = r[row];
        var cn = { run: '运行', ready: '就绪', block: '阻塞', io: 'I/O', done: '完成' }[st] || st;
        return '<div class="f-cell ' + st + '" title="' + cn + '"></div>';
      }).join('');
      return '<div class="f-trow"><span class="f-tlabel">' + p.id + '</span>' + cells + '</div>';
    }).join('');
    el.statBody.innerHTML = s.procs.map(function (p) {
      return '<tr><td>' + p.id + '</td><td>' + SN[p.state] + '</td><td>总进度 ' + p.prog + '% · 第 ' + p.phase + ' 阶段</td><td>本段剩余 ' + (p.state === 'done' ? 0 : p.rem) + '</td></tr>';
    }).join('') +
      '<tr><td>CPU</td><td>' + (s.cpu || '空闲') + '</td><td>I/O = ' + (s.io || '空闲') + '</td><td>单 CPU，配合 I/O 设备并行工作</td></tr>';
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.clock.textContent = s.t;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.timeCur.textContent = s.t;
    el.timeTotal.textContent = steps[steps.length - 1].t;
    el.stepDesc.textContent = s.desc;
    if (mode === 'concur') renderConcur(s);
    else if (mode === 'share') renderShare(s);
    else if (mode === 'virt') renderVirt(s);
    else renderAsync(s);
    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    stop();
    steps = simulate();
    idx = 0;
    el.stageTitle.textContent = TITLE[mode];
    el.stageConcur.hidden = mode !== 'concur';
    el.stageShare.hidden = mode !== 'share';
    el.stageVirt.hidden = mode !== 'virt';
    el.stageAsync.hidden = mode !== 'async';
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
    }, 900 / speed);
  }

  root.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      mode = b.dataset.mode;
      rebuild();
    });
  });
  el.btnAlt.addEventListener('click', function () { alt = !alt; rebuild(); });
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

  rebuild();
})();
