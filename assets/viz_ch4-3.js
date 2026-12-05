/* ============================================================
   空闲空间管理 · 交互式动画演示
   空闲表法 / 空闲链表法 / 位示图法 / 成组链接法
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;

  var $ = function (id) { return document.getElementById(id); };
  var LABEL = {
    table: '空闲表法 Free List Table',
    chain: '空闲链表法 Free Block List',
    bitmap: '位示图法 Bitmap',
    group: '成组链接法 Grouped Link'
  };
  var mode = 'table', steps = [], idx = 0, timer = null, speed = 1;

  var el = {
    freeName: $('freeName'), freeCount: $('freeCount'),
    diskGrid: $('diskGrid'), dsBox: $('dsBox'), dsNote: $('dsNote'),
    stepCur: $('stepCur'), stepTotal: $('stepTotal'), stepDesc: $('stepDesc'),
    statBody: $('statBody'),
    btnReset: $('btnReset'), btnPrev: $('btnPrev'), btnPlay: $('btnPlay'), btnNext: $('btnNext')
  };

  function cp(o) { var r = {}; for (var k in o) r[k] = o[k]; return r; }
  function snap(snaps, o) {
    var free = o.disk.filter(function (d) {
      return d.state === 'free' || d.state === 'top' || d.state === 'link';
    }).length;
    snaps.push({
      desc: o.desc, mode: mode, phase: o.phase,
      disk: o.disk.map(function (d) { return { no: d.no, state: d.state, hi: !!d.hi }; }),
      ds: o.ds, note: o.note || '', free: free,
      action: o.action || '—', target: o.target || '—'
    });
  }
  function mkDisk(n, from, to, fn) {
    var a = [];
    for (var i = from; i <= to; i++) a.push({ no: i, state: fn(i), hi: false });
    return a;
  }
  function hiBlock(disk, no) { disk.forEach(function (d) { if (d.no === no) d.hi = true; }); }

  // ---------- 1. 空闲表法 ----------
  function tableSteps() {
    var snaps = [];
    var exts = [{ s: 0, c: 4 }, { s: 7, c: 3 }, { s: 12, c: 4 }];
    function disk() {
      return mkDisk(16, 0, 15, function (i) {
        var free = exts.some(function (e) { return i >= e.s && i < e.s + e.c; });
        return free ? 'free' : 'used';
      });
    }
    function ds(scanIdx, actIdx) {
      return {
        type: 'table',
        rows: exts.map(function (e, i) {
          return { s: e.s, c: e.c, scan: i === scanIdx, act: i === actIdx };
        })
      };
    }
    snap(snaps, {
      desc: '初始：磁盘 16 个块中，空闲区用“空闲表”记录为三段连续区域：[0,4)、[7,3)、[12,4)，其余块已分配。',
      phase: '初始', disk: disk(), ds: ds(-1, -1),
      note: '空闲表：每个表项记录一个连续空闲区的起始块号和块数。', action: '初始化', target: '—'
    });

    // 分配 2 块：首次适应
    var d1 = disk(); var rows1 = ds(0, -1);
    snap(snaps, {
      desc: '分配 2 块（首次适应）：检查第一个表项 [起始 0，块数 4]，4 ≥ 2，可以满足，从该区低地址端分配。',
      phase: '分配·查找', disk: d1, ds: rows1,
      note: '首次适应：从表首开始找第一个满足大小的空闲区。', action: '分配 2 块', target: '块 0、1'
    });
    exts[0] = { s: 2, c: 2 };
    var d2 = disk(); hiBlock(d2, 0); hiBlock(d2, 1);
    snap(snaps, {
      desc: '分出块 0、1：原表项 [0,4) 收缩为 [起始 2，块数 2]。此方式无需改动磁盘上的块内容，只改表。',
      phase: '分配·完成', disk: d2, ds: ds(-1, 0),
      note: '分配后表项起始块号后移、块数减少。', action: '分配 2 块', target: '块 0、1'
    });

    // 分配 3 块：跳过不足的表项
    snap(snaps, {
      desc: '分配 3 块：检查表项 [2,2)，块数 2 < 3，不满足，跳过继续向后查找。',
      phase: '分配·查找', disk: disk(), ds: ds(0, -1),
      note: '空闲表分配需顺序扫描表项，直到找到足够大的空闲区。', action: '分配 3 块', target: '扫描中'
    });
    snap(snaps, {
      desc: '检查表项 [7,3)，块数 3 ≥ 3，正好满足，选中该空闲区。',
      phase: '分配·查找', disk: disk(), ds: ds(1, -1),
      note: '首次适应选中 [7,3)。', action: '分配 3 块', target: '块 7~9'
    });
    exts.splice(1, 1);
    var d3 = disk(); hiBlock(d3, 7); hiBlock(d3, 8); hiBlock(d3, 9);
    snap(snaps, {
      desc: '分出块 7、8、9：该空闲区恰好用完，对应表项从空闲表中删除。',
      phase: '分配·完成', disk: d3, ds: ds(-1, -1),
      note: '空闲区被完全分配时，删除该表项。', action: '分配 3 块', target: '块 7~9'
    });

    // 回收 0、1：与相邻空闲区合并
    exts[0] = { s: 0, c: 4 };
    var d4 = disk(); hiBlock(d4, 0); hiBlock(d4, 1);
    snap(snaps, {
      desc: '回收块 0、1：新空闲区 [0,2) 与后邻的 [2,2) 地址连续，合并为一个表项 [起始 0，块数 4]。',
      phase: '回收·合并', disk: d4, ds: ds(-1, 0),
      note: '回收时必须检查前后相邻空闲区，能合并则合并，避免碎片。', action: '回收 2 块', target: '块 0、1'
    });

    // 回收 7~9：插入新表项
    exts.push({ s: 7, c: 3 });
    exts.sort(function (a, b) { return a.s - b.s; });
    var d5 = disk(); hiBlock(d5, 7); hiBlock(d5, 8); hiBlock(d5, 9);
    snap(snaps, {
      desc: '回收块 7~9：其前后都是已分配块，无法合并，按起始块号有序插入新表项 [7,3)。',
      phase: '回收·插入', disk: d5, ds: ds(-1, 1),
      note: '空闲表始终保持按起始块号递增排列。', action: '回收 3 块', target: '块 7~9'
    });
    snap(snaps, {
      desc: '演示结束：空闲表恢复到 [0,4)、[7,3)、[12,4)。可切换其他管理方法对比。',
      phase: '完成', disk: disk(), ds: ds(-1, -1),
      note: '优点：连续分配快；缺点：需顺序扫描表，且要维护合并。', action: '完成', target: '—'
    });
    return snaps;
  }

  // ---------- 2. 空闲链表法 ----------
  function chainSteps() {
    var snaps = [];
    var chain = [0, 1, 2, 3, 7, 8, 9, 12, 13, 14, 15];
    function disk() {
      return mkDisk(16, 0, 15, function (i) { return chain.indexOf(i) >= 0 ? 'free' : 'used'; });
    }
    function ds(act) {
      return { type: 'chain', head: chain.length ? chain[0] : null, nodes: chain.slice(), act: act };
    }
    snap(snaps, {
      desc: '初始：所有空闲块用链表串起来，空闲块链表为 0 → 1 → 2 → 3 → 7 → 8 → 9 → 12 → 13 → 14 → 15 → 空。',
      phase: '初始', disk: disk(), ds: ds(null),
      note: '空闲链表：每个空闲块内藏一个指向下一个空闲块的指针，超级块保存链头指针。', action: '初始化', target: '—'
    });

    var b = chain.shift();
    var d1 = disk(); hiBlock(d1, b);
    snap(snaps, {
      desc: '分配 1 块：取链头块 ' + b + '，链头指针后移到 ' + chain[0] + '；块 ' + b + ' 从链中摘除并置为已分配。',
      phase: '分配', disk: d1, ds: ds(b),
      note: '分配只需修改链头，时间复杂度 O(1)。', action: '分配 1 块', target: '块 ' + b
    });
    b = chain.shift();
    var d2 = disk(); hiBlock(d2, b);
    snap(snaps, {
      desc: '再分配 1 块：取链头块 ' + b + '，链头后移到 ' + chain[0] + '。',
      phase: '分配', disk: d2, ds: ds(b),
      note: '连续分配多块时需连续摘链头。', action: '分配 1 块', target: '块 ' + b
    });

    chain.unshift(4);
    var d3 = disk(); hiBlock(d3, 4);
    snap(snaps, {
      desc: '回收块 4：令块 4 的指针指向原链头 ' + chain[1] + '，再把链头改为 4，链变为 4 → ' + chain[1] + ' → …。',
      phase: '回收', disk: d3, ds: ds(4),
      note: '回收采用“头插法”，把空闲块压到链头，O(1) 完成。', action: '回收 1 块', target: '块 4'
    });
    chain.unshift(6);
    var d4 = disk(); hiBlock(d4, 6);
    snap(snaps, {
      desc: '回收块 6：同样头插到链头，链头变为 6，空闲链表为 6 → 4 → ' + chain[2] + ' → …。',
      phase: '回收', disk: d4, ds: ds(6),
      note: '链表法不需要合并相邻块，但无法高效支持按地址连续分配。', action: '回收 1 块', target: '块 6'
    });
    snap(snaps, {
      desc: '演示结束：空闲块链表更新为 6 → 4 → ' + chain.slice(2).join(' → ') + ' → 空。',
      phase: '完成', disk: disk(), ds: ds(null),
      note: '优点：分配回收简单；缺点：不能随机访问，只能顺序遍历。', action: '完成', target: '—'
    });
    return snaps;
  }

  // ---------- 3. 位示图法 ----------
  function bitmapSteps() {
    var snaps = [];
    var bits = [0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0];
    function disk() {
      return mkDisk(16, 0, 15, function (i) { return bits[i] === 0 ? 'free' : 'used'; });
    }
    function ds(scanIdx, flipIdx) {
      return { type: 'bitmap', bits: bits.slice(), scan: scanIdx, flip: flipIdx };
    }
    snap(snaps, {
      desc: '初始：用 16 个二进制位对应 16 个磁盘块，0 表示空闲、1 表示已分配。当前有 11 个空闲块。',
      phase: '初始', disk: disk(), ds: ds(-1, -1),
      note: '块号 b 对应字号 i = ⌊b/16⌋、位号 j = b mod 16，本例只有 1 个字。', action: '初始化', target: '—'
    });

    [0, 1, 2].forEach(function (blk) {
      var dScan = disk(); hiBlock(dScan, blk);
      snap(snaps, {
        desc: '分配扫描：从低位向高位找第一个 0，第 ' + blk + ' 位为 0，说明块 ' + blk + ' 空闲。',
        phase: '分配·扫描', disk: dScan, ds: ds(blk, -1),
        note: '位示图驻留内存，扫描位即可找到空闲块，无需访问磁盘。', action: '分配块', target: '块 ' + blk
      });
      bits[blk] = 1;
      var dFlip = disk(); hiBlock(dFlip, blk);
      snap(snaps, {
        desc: '把第 ' + blk + ' 位由 0 置 1，表示块 ' + blk + ' 已分配；位示图在内存中原地更新。',
        phase: '分配·置位', disk: dFlip, ds: ds(-1, blk),
        note: '置 1 = 分配，置 0 = 回收。', action: '分配块', target: '块 ' + blk
      });
    });

    [4, 10].forEach(function (blk) {
      bits[blk] = 0;
      var d = disk(); hiBlock(d, blk);
      snap(snaps, {
        desc: '回收块 ' + blk + '：字号 = ⌊' + blk + '/16⌋ = 0，位号 = ' + blk + ' mod 16 = ' + blk + '。把该位由 1 清 0。',
        phase: '回收·清零', disk: d, ds: ds(-1, blk),
        note: '位示图占用空间极小（每块 1 位），适合大容量磁盘。', action: '回收块', target: '块 ' + blk
      });
    });
    snap(snaps, {
      desc: '演示结束：位示图中块 0、1、2 已置 1，块 4、10 已清 0。',
      phase: '完成', disk: disk(), ds: ds(-1, -1),
      note: '优点：占用空间小、可快速查找连续空闲块；缺点：位示图需常驻内存。', action: '完成', target: '—'
    });
    return snaps;
  }

  // ---------- 4. 成组链接法 ----------
  function groupSteps() {
    var snaps = [];
    var CAP = 4;
    // 栈底是链接块，栈顶是下一次要分配的块（经典 UNIX 做法）
    var sb = { nfree: 3, stack: [20, 21, 22] };
    var groups = {
      20: { nfree: 3, list: [25, 23, 24], last: false },
      25: { nfree: 3, list: [28, 26, 27], last: false },
      28: { nfree: 2, list: [29, 30], last: true }
    };
    var used = {};
    function linkBlock() { return sb.stack.length ? sb.stack[0] : null; }
    function actLink() {
      var lb = linkBlock();
      return (lb !== null && groups[lb] && !used[lb]) ? lb : null;
    }
    function disk() {
      return mkDisk(16, 20, 34, function (i) {
        if (used[i]) return 'used';
        var pos = sb.stack.indexOf(i);
        if (pos >= 0) {
          if (i === sb.stack[sb.stack.length - 1]) return 'top';
          if (pos === 0 && groups[i]) return 'link';
          return 'free';
        }
        if (groups[i]) return 'link';
        // 仍列在某组清单中的块也是空闲块；其余块视为已被文件占用
        var inList = Object.keys(groups).some(function (k) {
          return groups[k].list.indexOf(i) >= 0;
        });
        return inList ? 'free' : 'used';
      });
    }
    function ds() {
      return {
        type: 'group',
        sb: { nfree: sb.nfree, stack: sb.stack.slice(), cap: CAP, link: linkBlock() },
        groups: Object.keys(groups).map(function (k) {
          var no = parseInt(k, 10), g = groups[no];
          return {
            block: no, nfree: g.nfree, list: g.list.slice(), last: g.last,
            state: used[no] ? 'used' : (no === actLink() ? 'active' : 'next')
          };
        }).sort(function (a, b) { return a.block - b.block; })
      };
    }
    function push(desc, phase, action, target, note) {
      var d = disk();
      if (target !== '—') {
        var m = /块\s*(\d+)/.exec(target);
        if (m) hiBlock(d, parseInt(m[1], 10));
      }
      snap(snaps, { desc: desc, phase: phase, disk: d, ds: ds(), note: note || '', action: action, target: target });
    }

    push('初始：超级块空闲块栈 [20, 21, 22]，栈底 20 是链接块，栈顶 22 是下一次要分配的块；块 20 中记录下一组 [25, 23, 24]。每组最多 ' + CAP + ' 块。',
      '初始', '初始化', '—',
      '成组链接法把空闲块分组，用每组的第一块（链接块）保存下一组的块数和块号，把长链压缩成极少几次磁盘读。');

    // 依次分配：栈内直接弹栈；弹到栈底链接块时先读入下一组
    [22, 21, 20, 24, 23, 25, 27, 26, 28, 30, 29].forEach(function (blk) {
      var wasLink = (blk === linkBlock());
      var g = groups[blk];
      sb.stack.pop(); sb.nfree--;
      used[blk] = true;
      var reloaded = null;
      if (sb.nfree === 0 && g && !g.last) {
        sb.nfree = g.nfree;
        sb.stack = g.list.slice();
        reloaded = g;
      }
      var desc, phase, note;
      if (reloaded) {
        desc = '分配块 ' + blk + '：它是本组链接块，弹出后栈已空。先读出其中记录的下一组 ' + reloaded.nfree +
          ' 个块号 [' + reloaded.list.join(', ') + '] 装入超级块，再把块 ' + blk + ' 分出去作数据块。';
        phase = '分配·装入新组';
        note = '链接块本身也是空闲块；读出它的内容后才能把它分配掉，否则下一组信息会丢失。';
      } else if (wasLink) {
        desc = '分配块 ' + blk + '：弹出链接块后栈空，这是最后一组，没有下一组可装入，空闲空间耗尽。';
        phase = '分配·栈空';
        note = '最后一组不再设置指向下一组的链接块。';
      } else {
        desc = '分配块 ' + blk + '：从超级块栈顶直接弹出，栈变为 [' + sb.stack.join(', ') + ']，空闲块数 ' + sb.nfree + '。';
        phase = '分配·弹栈';
        note = '只要栈内还有块号，分配就是内存中的弹栈操作，无需访问磁盘。';
      }
      push(desc, phase, '分配 1 块', '块 ' + blk, note);
    });

    // 回收：压入栈顶；栈满时把整栈写入新回收块作为新链接块
    [30, 31, 32, 33].forEach(function (blk) {
      delete used[blk];
      sb.stack.push(blk); sb.nfree++;
      var full = sb.nfree === CAP;
      push('回收块 ' + blk + '：压入超级块栈顶，空闲块数 ' + sb.nfree +
        (full ? '，栈已满（' + CAP + ' 块）；下次回收时需要把整栈写入新的链接块。' : '。'),
        '回收·压栈', '回收 1 块', '块 ' + blk,
        '回收一般是压栈；栈满时才“借”被回收的块保存当前整栈，形成新的链接块。');
    });

    delete used[34];
    var saved = sb.stack.slice(), savedN = sb.nfree;
    groups[34] = { nfree: savedN, list: saved, last: false };
    sb.stack = [34]; sb.nfree = 1;
    push('回收块 34：栈已满，把整栈 [' + saved.join(', ') + '] 写入块 34 作为新的链接块；超级块重置为 [34]，其中 34 既是栈底链接块也是栈顶。',
      '回收·建新组', '回收 1 块', '块 34',
      '这是成组链接法的关键：用新回收的块保存旧栈，链接可以不断延伸，而平时只在超级块（内存）中操作。');

    push('演示结束：超级块栈 [34] 的栈底链接块 34 中保存着上一组 [30, 31, 32, 33]，再往下还能继续分组。',
      '完成', '完成', '—',
      '优点：分配回收通常只在超级块中进行，磁盘 I/O 极少，UNIX 系统采用此法。');
    return snaps;
  }

  // ---------- 渲染 ----------
  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    el.freeName.textContent = LABEL[mode];
    el.freeCount.textContent = s.free;
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.stepDesc.textContent = s.desc;
    el.dsNote.textContent = s.note;

    el.diskGrid.innerHTML = s.disk.map(function (d) {
      var label = d.state === 'free' ? '空闲' : (d.state === 'used' ? '占用' : (d.state === 'link' ? '链接块' : '栈顶'));
      return '<div class="f3-blk ' + d.state + (d.hi ? ' hi' : '') + '">' +
        '<span class="f3-bno">' + d.no + '</span><span class="f3-btxt">' + label + '</span></div>';
    }).join('');

    var ds = s.ds, html = '';
    if (ds.type === 'table') {
      html = '<div class="f3-subtitle">空闲块表（起始块号 / 块数）</div>' +
        '<table class="f3-tab"><thead><tr><th>表项</th><th>起始块号</th><th>块数</th><th>状态</th></tr></thead><tbody>' +
        (ds.rows.length ? ds.rows.map(function (r, i) {
          return '<tr class="' + (r.act ? 'act' : (r.scan ? 'scan' : '')) + '"><td>' + (i + 1) + '</td><td>' + r.s + '</td><td>' + r.c + '</td><td>' +
            (r.act ? '本次修改' : (r.scan ? '正在检查' : '正常')) + '</td></tr>';
        }).join('') : '<tr><td colspan="4" class="f3-empty">（空表，无空闲块）</td></tr>') +
        '</tbody></table>';
    } else if (ds.type === 'chain') {
      html = '<div class="f3-subtitle">空闲块链表（头指针 head = ' + (ds.head === null ? '空' : ds.head) + '）</div>' +
        '<div class="f3-chain">' + '<span class="f3-head">head</span>' +
        (ds.nodes.length ? ds.nodes.map(function (n) {
          return '<span class="f3-cnode' + (n === ds.act ? ' act' : '') + '">' + n + '</span>';
        }).join('<span class="f3-carrow">→</span>') + '<span class="f3-carrow">→</span><span class="f3-nil">空</span>'
          : '<span class="f3-nil">空链表</span>') + '</div>';
    } else if (ds.type === 'bitmap') {
      html = '<div class="f3-subtitle">位示图（0 = 空闲，1 = 已分配）</div>' +
        '<div class="f3-bits">' + ds.bits.map(function (b, i) {
          var cls = 'f3-bit ' + (b ? 'one' : 'zero') + (i === ds.scan ? ' scan' : '') + (i === ds.flip ? ' flip' : '');
          return '<div class="' + cls + '"><span class="f3-bi">' + i + '</span><b>' + b + '</b></div>';
        }).join('') + '</div>';
    } else {
      var stackHTML = ds.sb.stack.length
        ? ds.sb.stack.map(function (v, i) {
          var cls = 'f3-slot' + (i === ds.sb.stack.length - 1 ? ' top' : '') +
            (i === 0 && ds.sb.link === v ? ' link' : '');
          return '<span class="' + cls + '">' + v + '</span>';
        }).join('')
        : '<span class="f3-empty">（空栈）</span>';
      var grpHTML = ds.groups.map(function (g) {
        return '<div class="f3-grp ' + g.state + '"><div class="f3-gh">链接块 ' + g.block + ' · 下一组 ' + g.nfree + ' 块</div>' +
          '<div class="f3-gl">' + g.list.map(function (v) { return '<span class="f3-gn">' + v + '</span>'; }).join('') + '</div></div>';
      }).join('');
      html = '<div class="f3-subtitle">超级块空闲块栈（容量 ' + ds.sb.cap + '，当前 ' + ds.sb.nfree + ' 块）</div>' +
        '<div class="f3-sb">' + stackHTML + '</div>' +
        '<div class="f3-subtitle" style="margin-top:12px">各组链接块（左 → 右为链接顺序）</div>' +
        '<div class="f3-grps">' + grpHTML + '</div>';
    }
    el.dsBox.innerHTML = html;

    var rows = [
      ['管理方法', LABEL[mode], '切换上方按钮对比四种方法'],
      ['当前操作', s.action, s.phase],
      ['操作对象', s.target, '舞台中高亮的块即本步操作的块'],
      ['当前空闲块数', String(s.free), s.mode === 'group' ? '含超级块栈与各链接块中的空闲块' : '由数据结构实时统计'],
      ['本步数据结构', s.phase, s.note]
    ];
    el.statBody.innerHTML = rows.map(function (r) {
      return '<tr><td>' + r[0] + '</td><td><b>' + r[1] + '</b></td><td>' + r[2] + '</td></tr>';
    }).join('');

    el.btnPrev.disabled = idx === 0;
    el.btnNext.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = mode === 'table' ? tableSteps() : mode === 'chain' ? chainSteps()
      : mode === 'bitmap' ? bitmapSteps() : groupSteps();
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
    }, 900 / speed);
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
