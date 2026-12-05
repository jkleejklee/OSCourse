/* ============================================================
   虚拟内存 · 页面置换算法交互演示（原生 JS，无依赖）
   FIFO / LRU / CLOCK / OPT，逐步展示命中、选牺牲页、装入与统计
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel.pm-viz');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };

  var DEFAULT_SEQ = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1];
  var ALGO = {
    fifo: { label: 'FIFO · 先进先出', short: 'FIFO', note: '淘汰最早装入内存的页' },
    lru: { label: 'LRU · 最近最久未用', short: 'LRU', note: '淘汰最长时间未被访问的页' },
    clock: { label: 'CLOCK · 时钟置换', short: 'CLOCK', note: '使用位为 1 给第二次机会，为 0 即淘汰' },
    opt: { label: 'OPT · 最佳置换', short: 'OPT', note: '淘汰将来最晚才使用的页（理论最优）' }
  };
  var KEYS = ['fifo', 'lru', 'clock', 'opt'];

  var el = {
    framesIn: $('pmFrames'), seqIn: $('pmSeq'), apply: $('pmApply'), preset: $('pmPreset'),
    algoName: $('pmAlgoName'), pos: $('pmPos'), len: $('pmLen'), strip: $('pmStrip'),
    framesBox: $('pmFramesBox'), aux: $('pmAux'), verdict: $('pmVerdict'),
    desc: $('pmDesc'), visited: $('pmVisited'), hit: $('pmHit'), fault: $('pmFault'),
    rate: $('pmRate'), rateTop: $('pmRateTop'), logBody: $('pmLogBody'), compare: $('pmCompareBody'),
    cur: $('pmCur'), total: $('pmTotal'),
    reset: $('pmReset'), prev: $('pmPrev'), play: $('pmPlay'), next: $('pmNext')
  };

  var algo = 'fifo', nFrame = 3, seq = DEFAULT_SEQ.slice();
  var steps = [], idx = 0, timer = null, speed = 1;

  function pct(f, t) { return t ? (f / t * 100).toFixed(2) + '%' : '0.00%'; }
  function fmtFrames(a) { return a.length ? '[' + a.join(', ') + ']' : '[]'; }

  function simulate(alg, n, sq) {
    var frames = [], fifo = [], last = {}, use = {}, hand = 0, hits = 0, faults = 0;
    var log = [], snaps = [];

    function distances(pos) {
      return frames.map(function (pg) {
        for (var k = pos + 1; k < sq.length; k++) if (sq[k] === pg) return k - pos;
        return 9999;
      });
    }
    function clockSlots() {
      var r = [];
      for (var k = 0; k < n; k++) {
        var pg = k < frames.length ? frames[k] : null;
        r.push({ page: pg, use: pg === null ? 0 : (use[pg] || 0) });
      }
      return r;
    }
    function add(o) {
      var s = Object.assign({
        phase: 'check', pos: 0, page: -1, hit: null, victim: null, victimIdx: -1,
        probe: -1, useBit: null, frames: [], fifo: [], lru: [], clock: [], hand: 0,
        optNext: [], meta: [], log: [], lastMap: {}, hits: 0, faults: 0, verdict: '', desc: '', done: false
      }, o);
      s.frames = frames.slice();
      s.fifo = fifo.slice();
      s.lru = frames.slice().sort(function (a, b) { return (last[b] || 0) - (last[a] || 0); });
      s.clock = clockSlots();
      s.hand = hand;
      s.optNext = distances(s.pos);
      s.log = log.slice();
      s.lastMap = Object.assign({}, last);
      s.hits = hits; s.faults = faults;
      s.meta = [];
      for (var k = 0; k < n; k++) {
        var pg = k < frames.length ? frames[k] : null;
        if (pg === null) { s.meta.push('空闲'); continue; }
        if (alg === 'fifo') s.meta.push('装入序 #' + (fifo.indexOf(pg) + 1));
        else if (alg === 'lru') s.meta.push('最近访问 t=' + last[pg]);
        else if (alg === 'clock') s.meta.push('使用位 ' + (use[pg] || 0));
        else s.meta.push(s.optNext[k] === 9999 ? '不再使用' : '下次 ' + s.optNext[k] + ' 次后');
      }
      snaps.push(s);
    }

    for (var i = 0; i < sq.length; i++) {
      var p = sq[i], exist = frames.indexOf(p) >= 0;
      add({
        phase: 'check', pos: i, page: p, hit: exist,
        verdict: '第 ' + (i + 1) + ' 次访问页 ' + p + '：' + (exist ? '命中' : '缺页') + '，当前内存 ' + fmtFrames(frames),
        desc: '取出访问串第 ' + (i + 1) + ' 个页号 ' + p + '，检查它是否已在内存块中。' + (exist ? '已存在，属于命中。' : '不存在，触发缺页中断，需要按 ' + ALGO[alg].short + ' 策略选择装入位置。')
      });

      if (exist) {
        hits++;
        if (alg === 'lru') last[p] = i;
        var hitExtra = (alg === 'lru') ? ' 同时把页 ' + p + ' 移到 LRU 链的最近使用端。' : (alg === 'clock' ? ' CLOCK 不修改使用位。' : '');
        log.push({ i: i, p: p, res: '命中', victim: '—', frames: frames.slice() });
        add({
          phase: 'hit', pos: i, page: p, hit: true,
          verdict: '命中：页 ' + p + ' 已在内存中，无需置换。' + hitExtra,
          desc: '页 ' + p + ' 命中，直接访问，不产生缺页。' + hitExtra + '截至目前命中 ' + hits + ' 次、缺页 ' + faults + ' 次。'
        });
        continue;
      }

      faults++;
      var victim = null, victimIdx = -1;

      if (frames.length < n) {
        victimIdx = frames.length;
        add({
          phase: 'victim', pos: i, page: p, hit: false, victimIdx: victimIdx,
          verdict: '缺页，但内存还有空闲页框 ' + victimIdx + '，直接装入页 ' + p + '，无需淘汰。',
          desc: '内存块尚未装满，把页 ' + p + ' 放入空闲页框 ' + victimIdx + ' 即可，不产生牺牲页。'
        });
      } else if (alg === 'fifo') {
        victim = fifo[0]; victimIdx = frames.indexOf(victim);
        add({
          phase: 'victim', pos: i, page: p, hit: false, victim: victim, victimIdx: victimIdx,
          verdict: 'FIFO 选择页 ' + victim + ' 作为牺牲页：它是队列 head，最早被装入。',
          desc: '沿 FIFO 队列 ' + fmtFrames(fifo) + ' 找到队首页 ' + victim + '（装入最早），淘汰它，新页将排到队尾。'
        });
      } else if (alg === 'lru') {
        var oldest = 0;
        for (var a = 1; a < frames.length; a++) if ((last[frames[a]] || 0) < (last[frames[oldest]] || 0)) oldest = a;
        victim = frames[oldest]; victimIdx = oldest;
        add({
          phase: 'victim', pos: i, page: p, hit: false, victim: victim, victimIdx: victimIdx,
          verdict: 'LRU 选择页 ' + victim + ' 作为牺牲页：它上次被访问在 t=' + last[victim] + '，最久未用。',
          desc: 'LRU 链从最近到最久为 ' + fmtFrames(frames.slice().sort(function (x, y) { return (last[y] || 0) - (last[x] || 0); })) + '，链尾页 ' + victim + ' 最久未被使用，选它淘汰。'
        });
      } else if (alg === 'opt') {
        var ds = distances(i), maxD = -1, vi = 0;
        for (var b = 0; b < ds.length; b++) if (ds[b] > maxD) { maxD = ds[b]; vi = b; }
        victim = frames[vi]; victimIdx = vi;
        var why = maxD === 9999 ? '将来不再被访问' : '下一次访问还要等 ' + maxD + ' 次，是最远的';
        add({
          phase: 'victim', pos: i, page: p, hit: false, victim: victim, victimIdx: victimIdx,
          verdict: 'OPT 选择页 ' + victim + '：它' + why + '，淘汰它代价最小。',
          desc: '查看未来访问串，计算每个驻留页的下次使用距离：' + frames.map(function (pg, k) { return '页 ' + pg + '=' + (ds[k] === 9999 ? '永不再用' : ds[k] + ' 次后'); }).join('，') + '。选距离最大的页 ' + victim + ' 淘汰。'
        });
      } else {
        var guard = 0;
        while (guard++ < 4 * n) {
          var vp = frames[hand], ub = use[vp] || 0;
          if (ub === 0) break;
          add({
            phase: 'clock-scan', pos: i, page: p, hit: false, probe: hand, useBit: 1,
            verdict: 'CLOCK 指针指向页框 ' + hand + '（页 ' + vp + '），使用位 = 1：给第二次机会，清 0 并前移。',
            desc: '页 ' + vp + ' 的使用位为 1，说明近期被访问过，暂不淘汰；把它清 0，指针移到下一个页框继续扫描。'
          });
          use[vp] = 0; hand = (hand + 1) % n;
        }
        victim = frames[hand]; victimIdx = hand;
        add({
          phase: 'clock-scan', pos: i, page: p, hit: false, victim: victim, victimIdx: victimIdx, probe: hand, useBit: 0,
          verdict: 'CLOCK 指针指向页框 ' + hand + '（页 ' + victim + '），使用位 = 0：选中为牺牲页。',
          desc: '扫描到页框 ' + hand + '，页 ' + victim + ' 的使用位已为 0，说明最近未被访问，淘汰它。'
        });
      }

      if (victim !== null) {
        if (alg === 'fifo') { fifo.shift(); fifo.push(p); }
        if (alg === 'lru') delete last[victim];
        if (alg === 'clock') { delete use[victim]; hand = (hand + 1) % n; }
        frames[victimIdx] = p;
      } else {
        frames.push(p);
        if (alg === 'fifo') fifo.push(p);
      }
      if (alg === 'clock') use[p] = 1;
      last[p] = i;
      log.push({ i: i, p: p, res: '缺页', victim: victim === null ? '—' : victim, frames: frames.slice() });
      add({
        phase: 'load', pos: i, page: p, hit: false, victim: victim, victimIdx: victimIdx,
        verdict: '装入页 ' + p + ' 到页框 ' + victimIdx + (victim !== null ? '，替换页 ' + victim : '') + '。本次缺页处理完成。',
        desc: '把页 ' + p + ' 写入页框 ' + victimIdx + (victim !== null ? '（原为页 ' + victim + '）' : '') + '，更新辅助结构。累计命中 ' + hits + ' 次、缺页 ' + faults + ' 次。'
      });
    }

    add({
      phase: 'summary', pos: sq.length, page: -1, done: true,
      verdict: '模拟结束：共访问 ' + sq.length + ' 次，命中 ' + hits + ' 次，缺页 ' + faults + ' 次，缺页率 ' + pct(faults, sq.length) + '。',
      desc: ALGO[alg].label + '完成：' + ALGO[alg].note + '。最终内存驻留页为 ' + fmtFrames(frames) + '。可切换算法或调整参数，比较不同策略的缺页率。'
    });
    return { snaps: snaps, hits: hits, faults: faults, total: sq.length };
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx], n = nFrame;
    el.algoName.textContent = ALGO[algo].label;
    el.pos.textContent = Math.min(s.pos + 1, seq.length);
    el.len.textContent = seq.length;
    el.cur.textContent = idx + 1;
    el.total.textContent = steps.length;
    el.desc.textContent = s.desc;

    var doneMap = {};
    s.log.forEach(function (r) { doneMap[r.i] = r.res; });
    el.strip.innerHTML = seq.map(function (pg, i) {
      var cls = i === s.pos ? ' cur' : (doneMap[i] ? (doneMap[i] === '命中' ? ' hit' : ' fault') : '');
      return '<span class="pm-pill' + cls + '" title="第 ' + (i + 1) + ' 次访问：页 ' + pg + '">' + pg + '</span>';
    }).join('');

    var fh = '';
    for (var k = 0; k < n; k++) {
      var pg = k < s.frames.length ? s.frames[k] : null;
      var cls = '';
      if (s.victimIdx === k && (s.phase === 'victim' || s.phase === 'clock-scan')) cls = ' victim';
      else if (s.phase === 'hit' && s.page === pg) cls = ' hit';
      else if (s.phase === 'load' && s.victimIdx === k) cls = ' new';
      else if (s.phase === 'check' && s.page === pg) cls = ' target';
      var text = pg === null ? '—' : pg;
      fh += '<div class="pm-frame' + cls + '"><div class="pm-fid">页框 ' + k + '</div><div class="pm-fp">' + text + '</div><div class="pm-fi">' + s.meta[k] + '</div></div>';
    }
    el.framesBox.innerHTML = fh;

    var ah = '';
    if (algo === 'fifo') {
      ah = '<span class="pm-tag">队首（最早）</span>' + (s.fifo.length ? s.fifo.map(function (pg) {
        return '<span class="pm-cell' + (s.victim === pg && (s.phase === 'victim' || s.phase === 'load') ? ' victim' : '') + '">' + pg + '</span>';
      }).join('<span class="pm-tag">→</span>') : '<span class="pm-cell">空</span>') +
        '<span class="pm-tag">队尾（最新）</span>';
    } else if (algo === 'lru') {
      ah = '<span class="pm-tag">最近使用</span>' + (s.lru.length ? s.lru.map(function (pg) {
        return '<span class="pm-cell' + (s.victim === pg && (s.phase === 'victim' || s.phase === 'load') ? ' victim' : (s.phase === 'hit' && s.page === pg ? ' cur' : '')) + '">' + pg + '<small> t=' + (s.lastMap[pg] === undefined ? 0 : s.lastMap[pg]) + '</small></span>';
      }).join('<span class="pm-tag">←</span>') : '<span class="pm-cell">空</span>') + '<span class="pm-tag">最久未用</span>';
    } else if (algo === 'clock') {
      ah = s.clock.map(function (c, k) {
        var cls = (s.probe === k && (s.phase === 'clock-scan' || s.phase === 'victim')) ? ' cur' : (c.use ? ' use1' : '');
        return '<span class="pm-cell ' + cls + '">框' + k + '：' + (c.page === null ? '空' : c.page) + '（位' + c.use + '）</span>';
      }).join('') + '<span class="pm-hand">▲ 指针 → 框 ' + s.hand + '</span>';
    } else {
      var future = seq.slice(s.pos + 1, s.pos + 9);
      ah = '<span class="pm-tag">未来访问</span>' + (future.length ? future.map(function (pg) { return '<span class="pm-cell">' + pg + '</span>'; }).join('') : '<span class="pm-cell">无</span>') +
        '<div style="width:100%;margin-top:8px">' + (s.frames.length ? s.frames.map(function (pg, k) {
          return '<span class="pm-cell' + (s.victim === pg && (s.phase === 'victim' || s.phase === 'load') ? ' victim' : '') + '">页 ' + pg + '：' + (s.optNext[k] === 9999 ? '永不再用' : s.optNext[k] + ' 次后') + '</span>';
        }).join('') : '') + '</div>';
    }
    el.aux.innerHTML = ah;

    el.verdict.className = 'pm-verdict';
    if (s.phase === 'hit') el.verdict.classList.add('hit');
    else if (s.phase === 'victim' || s.phase === 'clock-scan') el.verdict.classList.add('victim');
    else if (s.phase === 'load') el.verdict.classList.add('load');
    else if (s.phase === 'check' && s.hit === false) el.verdict.classList.add('fault');
    el.verdict.textContent = s.verdict;

    var total = s.hits + s.faults;
    el.visited.textContent = total;
    el.hit.textContent = s.hits;
    el.fault.textContent = s.faults;
    el.rate.textContent = pct(s.faults, total);
    el.rateTop.textContent = total ? Math.round(s.faults / total * 100) + '%' : '0%';

    el.logBody.innerHTML = s.log.map(function (r) {
      return '<tr><td>' + (r.i + 1) + '</td><td>' + r.p + '</td><td class="' + (r.res === '命中' ? 'h' : 'f') + '">' + r.res + '</td><td>' + r.victim + '</td><td>' + fmtFrames(r.frames) + '</td></tr>';
    }).join('') || '<tr><td colspan="5" style="color:var(--ink-faint)">尚未访问任何页面</td></tr>';

    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    var r = simulate(algo, nFrame, seq);
    steps = r.snaps;
    idx = 0;
    var results = KEYS.map(function (k) { return { key: k, r: simulate(k, nFrame, seq) }; });
    var best = Math.min.apply(null, results.map(function (x) { return x.r.faults; }));
    el.compare.innerHTML = results.map(function (x) {
      var rate = pct(x.r.faults, x.r.total);
      var judge = x.r.faults === best ? '本组最优（缺页最少）' : (x.key === 'opt' ? '理论下界，实际不可实现' : (x.key === 'fifo' ? '简单但可能出现 Belady 异常' : (x.key === 'clock' ? 'LRU 的低开销近似' : '性能通常接近 OPT')));
      return '<tr' + (x.r.faults === best ? ' class="pm-best"' : '') + '><td><strong>' + ALGO[x.key].short + '</strong></td><td>' + x.r.hits + '</td><td>' + x.r.faults + '</td><td>' + rate + '</td><td>' + judge + '</td></tr>';
    }).join('');
    render();
  }

  function stop() { if (timer) { clearInterval(timer); timer = null; } el.play.textContent = '▶'; }
  function play() {
    if (timer) { stop(); return; }
    if (idx >= steps.length - 1) idx = 0;
    el.play.textContent = '❚❚';
    timer = setInterval(function () {
      if (idx >= steps.length - 1) { stop(); return; }
      idx++; render();
    }, 900 / speed);
  }

  function readParams() {
    var nf = parseInt(el.framesIn.value, 10);
    nFrame = (isNaN(nf) || nf < 2 || nf > 5) ? 3 : nf;
    el.framesIn.value = nFrame;
    var found = (el.seqIn.value.match(/\d+/g) || []).map(Number).filter(function (x) { return x >= 0 && x <= 99; }).slice(0, 24);
    seq = found.length ? found : DEFAULT_SEQ.slice();
    el.seqIn.value = seq.join(' ');
  }

  root.querySelectorAll('.algo-tab').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      algo = b.dataset.algo;
      stop(); rebuild();
    });
  });
  el.apply.addEventListener('click', function () { readParams(); stop(); rebuild(); });
  el.seqIn.addEventListener('keydown', function (e) { if (e.key === 'Enter') { readParams(); stop(); rebuild(); } });
  el.preset.addEventListener('click', function () {
    el.framesIn.value = 3;
    el.seqIn.value = DEFAULT_SEQ.join(' ');
    readParams(); stop(); rebuild();
  });
  el.play.addEventListener('click', play);
  el.prev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.next.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.reset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); speed = parseFloat(b.dataset.speed);
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
