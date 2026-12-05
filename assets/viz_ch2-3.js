/* ============================================================
   同步与互斥 · 交互式演示（原生 JS，无依赖）
   生产者-消费者 / 读者-写者 / 哲学家进餐
   ============================================================ */
(function () {
  var root = document.querySelector('.viz-panel');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var el = {
    modeName: $('b23ModeName'), n: $('b23N'), nVal: $('b23NVal'),
    pcStage: $('b23PcStage'), rwStage: $('b23RwStage'), phStage: $('b23PhStage'),
    prod: $('b23ProdState'), cons: $('b23ConsState'), buffer: $('b23Buffer'), inout: $('b23InOut'),
    semEmpty: $('b23SemEmpty'), semFull: $('b23SemFull'), semMutex: $('b23SemMutex'),
    waitEmpty: $('b23WaitEmpty'), waitFull: $('b23WaitFull'), waitMutex: $('b23WaitMutex'),
    produced: $('b23Produced'), consumed: $('b23Consumed'), pcCode: $('b23PcCode'),
    rc: $('b23Rc'), rwSem: $('b23RwSem'), mutexSem: $('b23MutexSem'), rwOwner: $('b23RwOwner'),
    rwReaders: $('b23RwReaders'), rwWriter: $('b23RwWriter'), rwWait: $('b23RwWait'), rwCode: $('b23RwCode'),
    phTable: $('b23PhTable'), phRoom: $('b23PhRoom'), phWait: $('b23PhWait'), phCode: $('b23PhCode'),
    stepCur: $('b23StepCur'), stepTotal: $('b23StepTotal'),
    reset: $('b23Reset'), prev: $('b23Prev'), play: $('b23Play'), next: $('b23Next'),
    desc: $('b23Desc'), statHead: $('b23StatHead'), statBody: $('b23StatBody')
  };
  if (!el.pcStage || !el.desc) return;

  var mode = 'pc', N = 4, steps = [], idx = 0, timer = null, speed = 1;

  var PC_CODE = [
    'producer() {',
    '  while (true) {',
    '    item = produce();                 // 生产产品',
    '    P(empty);                         // 申请空槽（同步）',
    '    P(mutex);                         // 进入临界区（互斥）',
    '    buffer[in] = item; in = (in+1)%N;',
    '    V(mutex);                         // 退出临界区',
    '    V(full);                          // 产品数加一',
    '  }',
    '}',
    'consumer() {',
    '  while (true) {',
    '    P(full);                          // 申请产品（同步）',
    '    P(mutex);                         // 进入临界区（互斥）',
    '    item = buffer[out]; out=(out+1)%N;',
    '    V(mutex);                         // 退出临界区',
    '    V(empty);                         // 空槽数加一',
    '    consume(item);',
    '  }',
    '}'
  ];
  var RW_CODE = [
    'reader_i() {',
    '  while (true) {',
    '    P(mutex);                 // 保护读计数 rc',
    '    rc++;',
    '    if (rc == 1) P(rw);       // 首个读者锁住写者',
    '    V(mutex);',
    '    read();                   // 多个读者可并发读',
    '    P(mutex);',
    '    rc--;',
    '    if (rc == 0) V(rw);       // 最后读者释放写者',
    '    V(mutex);',
    '  }',
    '}',
    'writer_i() {',
    '  while (true) {',
    '    P(rw);                    // 写者独占',
    '    write();',
    '    V(rw);',
    '  }',
    '}'
  ];
  var PH_CODE = [
    'semaphore room = 4;            // 最多 4 人同时拿筷子',
    'philosopher(i) {',
    '  while (true) {',
    '    think();',
    '    P(room);                   // 进门受限，破坏循环等待',
    '    拿左筷 c[i];',
    '    拿右筷 c[(i+1) % 5];',
    '    eat();',
    '    放下两根筷子;',
    '    V(room);',
    '  }',
    '}'
  ];

  function q(list) { return list.length ? list.join('、') : '空'; }
  function stateText(name, block) { return block ? name + '（阻塞于 ' + block + '）' : name; }
  function codeHtml(lines, hl) {
    return lines.map(function (l, i) {
      return '<span' + (hl === i ? ' class="hl"' : '') + '>' + l + '</span>';
    }).join('');
  }

  /* ---------------- 生产者-消费者 ---------------- */
  function simPC() {
    var empty = N, full = 0, mutex = 1;
    var buf = [], i;
    for (i = 0; i < N; i++) buf.push(null);
    var inP = 0, outP = 0, produced = 0, consumed = 0;
    var pBlock = null, cBlock = null, pHold = false, cHold = false;
    var pProd = '—', cProd = '—', slot = -1, hotSem = null, out = [];

    function emit(who, op, desc, line, sl, hs) {
      var pState = pBlock ? '阻塞' : (who === 'P' ? '运行' : '就绪');
      var cState = cBlock ? '阻塞' : (who === 'C' ? '运行' : '就绪');
      var wq = { empty: [], full: [], mutex: [] };
      if (pBlock) wq[pBlock].push('生产者');
      if (cBlock) wq[cBlock].push('消费者');
      out.push({
        mode: 'pc', who: who, op: op, desc: desc, line: line, slot: sl, hotSem: hs,
        empty: empty, full: full, mutex: mutex, buf: buf.slice(), in: inP, out: outP,
        pState: pState, cState: cState, pBlock: pBlock, cBlock: cBlock,
        pHold: pHold, cHold: cHold, pProd: pProd, cProd: cProd,
        produced: produced, consumed: consumed, wait: wq,
        stat: [
          ['empty（空槽）', empty, '初值 N = ' + N + '；P(empty) 减一，V(empty) 加一'],
          ['full（产品）', full, '初值 0；V(full) 加一，P(full) 减一'],
          ['mutex（互斥）', mutex, '1 = 临界区空闲，0 = 已被占用'],
          ['生产者', stateText(pState, pBlock), pHold ? '持有 mutex，正在临界区' : '未持有 mutex'],
          ['消费者', stateText(cState, cBlock), cHold ? '持有 mutex，正在临界区' : '未持有 mutex'],
          ['in / out', inP + ' / ' + outP, '环形缓冲区读写指针'],
          ['已生产 / 已消费', produced + ' / ' + consumed, '本地产品：' + pProd + ' / ' + cProd]
        ]
      });
    }

    cBlock = 'full';
    emit('C', 'P(full)', '消费者先运行执行 P(full)：full = 0，说明缓冲区中没有产品可取，消费者进入阻塞态并挂在 full 的等待队列上。此时它还没有碰 mutex，不会妨碍生产者进入临界区。', 12, -1, 'full');

    pProd = 'A';
    emit('P', '生产产品', '生产者生产产品 A，暂存于自己的局部变量中。注意：只有执行到 buffer[in] = item 时产品才真正进入共享缓冲区。', 2, -1, null);

    empty--;
    emit('P', 'P(empty)', 'P(empty)：empty 由 ' + N + ' 减为 ' + (N - 1) + '，占用一个空槽名额。若 empty 初值为 0，生产者会在这一步阻塞，从而不会向满缓冲区写入。', 3, -1, 'empty');

    mutex = 0; pHold = true;
    emit('P', 'P(mutex)', 'P(mutex)：mutex 由 1 变为 0，生产者获得互斥锁进入临界区；此刻任何想访问缓冲区的其他进程都只能等待。', 4, -1, 'mutex');

    slot = inP; buf[inP] = '产品 ' + pProd; inP = (inP + 1) % N;
    emit('P', '放入 buffer[in]', '生产者把产品 A 写入槽 ' + slot + '，in 指针推进到 ' + inP + '（模 N 形成环形缓冲）。写入动作位于互斥保护的临界区内。', 5, slot, null);

    mutex = 1; pHold = false;
    emit('P', 'V(mutex)', 'V(mutex)：mutex 由 0 恢复为 1，生产者退出临界区，等待 mutex 的进程可被唤醒。V(mutex) 必须在访问共享数据之后执行。', 6, -1, 'mutex');

    full++; cBlock = null;
    emit('P', 'V(full)', 'V(full)：full 由 0 变为 1，产品数增加；同时唤醒阻塞在 full 上的消费者，使其转为就绪态。阻塞进程不能自行恢复，必须靠别的进程执行 V 操作唤醒。', 7, -1, 'full');

    full--;
    emit('C', 'P(full)', '消费者被唤醒后重新调度，重试 P(full)：full 由 1 减为 0，成功获得取产品的资格，接着才会去申请 mutex。', 12, -1, 'full');

    mutex = 0; cHold = true;
    emit('C', 'P(mutex)', 'P(mutex)：mutex 由 1 变为 0，消费者进入临界区，保证"放产品"与"取产品"不会交错执行。', 13, -1, 'mutex');

    pProd = 'B';
    emit('P', '生产产品', '生产者生产产品 B。消费者虽持有 mutex，但在临界区内被调度切换出去——互斥锁仍然由消费者持有，这正是下面生产者会阻塞的原因。', 2, -1, null);

    empty--;
    emit('P', 'P(empty)', 'P(empty)：empty 由 ' + (N - 1) + ' 减为 ' + (N - 2) + '，生产者为产品 B 再占一个空槽。', 3, -1, 'empty');

    pBlock = 'mutex';
    emit('P', 'P(mutex)', 'P(mutex)：mutex 仍为 0（消费者尚未退出临界区），生产者阻塞在 mutex 等待队列上。这体现了互斥的实质：一次只允许一个进程进入临界区。', 4, -1, 'mutex');

    slot = outP; cProd = buf[outP]; buf[outP] = null; outP = (outP + 1) % N;
    emit('C', '从 buffer[out] 取出', '消费者从槽 ' + slot + ' 取出产品 A，out 指针推进到 ' + outP + '；生产者仍在 mutex 上等待。', 14, slot, null);

    mutex = 1; cHold = false; pBlock = null;
    emit('C', 'V(mutex)', 'V(mutex)：mutex 由 0 变为 1，消费者退出临界区，并唤醒等待 mutex 的生产者，生产者转为就绪态。', 15, -1, 'mutex');

    empty++;
    emit('C', 'V(empty)', 'V(empty)：empty 由 ' + (N - 2) + ' 增为 ' + (N - 1) + '，释放一个空槽名额；若有生产者阻塞在 empty 上，此操作会唤醒它。', 16, -1, 'empty');

    consumed++; cProd = '—';
    emit('C', '消费产品', '消费者消费掉取出的产品 A，一轮循环结束，程序计数器回到循环开头。', 17, -1, null);

    mutex = 0; pHold = true; pBlock = null;
    emit('P', 'P(mutex)', '生产者被唤醒后重试 P(mutex)：mutex 由 1 变为 0，进入临界区，继续执行上次未完成的放入操作。P 操作失败后要重试，而不是跳过。', 4, -1, 'mutex');

    slot = inP; buf[inP] = '产品 B'; inP = (inP + 1) % N;
    emit('P', '放入 buffer[in]', '生产者把产品 B 写入槽 ' + slot + '，in 指针推进到 ' + inP + '。', 5, slot, null);

    mutex = 1; pHold = false;
    emit('P', 'V(mutex)', 'V(mutex)：mutex 恢复为 1，生产者退出临界区。', 6, -1, 'mutex');

    full++; produced++; pProd = '—';
    emit('P', 'V(full)', 'V(full)：full 由 0 变为 1，产品 B 可用；生产者完成一轮并回到循环开头。', 7, -1, 'full');

    full--;
    emit('C', 'P(full)', '消费者执行 P(full)：full 由 1 减为 0，成功取得第二个产品。', 12, -1, 'full');

    mutex = 0; cHold = true;
    emit('C', 'P(mutex)', 'P(mutex)：mutex 由 1 变为 0，消费者再次进入临界区。', 13, -1, 'mutex');

    slot = outP; cProd = buf[outP]; buf[outP] = null; outP = (outP + 1) % N;
    emit('C', '从 buffer[out] 取出', '消费者取出槽 ' + slot + ' 中的产品 B，out 指针推进到 ' + outP + '。', 14, slot, null);

    mutex = 1; cHold = false;
    emit('C', 'V(mutex)', 'V(mutex)：mutex 恢复为 1，退出临界区。', 15, -1, 'mutex');

    empty++;
    emit('C', 'V(empty)', 'V(empty)：empty 恢复为 ' + N + '，缓冲区重新变为全空，若生产者阻塞在 empty 上会被唤醒。', 16, -1, 'empty');

    consumed++; cProd = '—';
    emit('C', '消费产品', '消费者消费掉产品 B，已消费数达到 2。', 17, -1, null);

    emit(null, '演示结束', '演示结束：empty = ' + empty + '，full = ' + full + '，mutex = ' + mutex + '，缓冲区回到初始状态。关键顺序：先 P(empty/full) 再 P(mutex)；若顺序颠倒，会出现"占着互斥锁等待资源"的死锁。', -1, -1, null);
    return out;
  }

  /* ---------------- 读者-写者 ---------------- */
  function simRW() {
    var rc = 0, rw = 1, mutexR = 1, owner = '空闲';
    var r1 = '未到达', r2 = '未到达', w1 = '未到达', waitW = '空', out = [];
    function emit(who, op, desc, line) {
      out.push({
        mode: 'rw', who: who, op: op, desc: desc, line: line,
        rc: rc, rw: rw, mutexR: mutexR, owner: owner, r1: r1, r2: r2, w1: w1, waitW: waitW,
        stat: [
          ['读计数 rc', rc, '记录当前正在读的读者数'],
          ['rw（读写互斥）', rw, '1 = 共享区空闲；0 = 被读者或写者占用'],
          ['mutex（保护 rc）', mutexR, '保证 rc 的增减是原子操作'],
          ['读者 R1', r1, r1 === '读中' ? '参与并发读' : '—'],
          ['读者 R2', r2, r2 === '读中' ? '参与并发读' : '—'],
          ['写者 W1', w1, w1 === '阻塞' ? '阻塞在 rw 上，等待读者全部离开' : '—'],
          ['共享区归属', owner, '读可共享，写必须独占']
        ]
      });
    }
    mutexR = 0;
    emit('R1', 'P(mutex)', '读者 R1 到达，先执行 P(mutex)：mutex 由 1 变为 0，获得对读计数 rc 的独占修改权。', 2);
    rc = 1;
    emit('R1', 'rc++', 'R1 将 rc 由 0 增加到 1，说明自己是第一个到达的读者。', 3);
    rw = 0; owner = '读者 R1';
    emit('R1', 'P(rw)', '因为 rc == 1，R1 执行 P(rw)：rw 由 1 变为 0，锁住共享区，阻止写者进入。', 4);
    mutexR = 1;
    emit('R1', 'V(mutex)', 'R1 执行 V(mutex) 释放 rc 的保护锁，其他读者现在可以安全地修改 rc。', 5);
    r1 = '读中';
    emit('R1', 'read()', 'R1 开始读共享数据。此时 rw = 0，写者无法进入。', 6);
    mutexR = 0;
    emit('R2', 'P(mutex)', '读者 R2 到达，执行 P(mutex) 保护 rc，mutex 1→0。', 2);
    rc = 2;
    emit('R2', 'rc++', 'R2 将 rc 由 1 增加到 2，表明已有两位读者。', 3);
    emit('R2', '跳过 P(rw)', '因为 rc != 1（不是第一个读者），R2 跳过 P(rw)，直接共享 R1 已经取得的读锁——读者之间可以同时读。', 4);
    mutexR = 1;
    emit('R2', 'V(mutex)', 'R2 执行 V(mutex)，释放 rc 的保护锁。', 5);
    r2 = '读中'; owner = 'R1、R2 并发读';
    emit('R2', 'read()', 'R1 与 R2 同时读共享数据，读-读不互斥，这正是读者-写者问题允许的情形。', 6);
    w1 = '阻塞'; waitW = 'W1（等待 rw）';
    emit('W1', 'P(rw)', '写者 W1 到达执行 P(rw)：rw 已为 0（读者持有），W1 阻塞在 rw 上。写必须与读互斥，不能与任何读者同时进行。', 15);
    mutexR = 0;
    emit('R1', 'P(mutex)', 'R1 读毕，先 P(mutex) 以获得修改 rc 的权限，mutex 1→0。', 7);
    rc = 1;
    emit('R1', 'rc--', 'R1 将 rc 由 2 减为 1，仍有 R2 在读。', 8);
    emit('R1', '不执行 V(rw)', '因为 rc != 0（还有读者），R1 不释放 rw，否则会在 R2 仍在读时放写者进来。', 9);
    mutexR = 1; r1 = '已离开';
    emit('R1', 'V(mutex)', 'R1 释放保护锁并离开。W1 仍需继续等待。', 10);
    mutexR = 0;
    emit('R2', 'P(mutex)', 'R2 读毕，执行 P(mutex) 保护 rc。', 7);
    rc = 0;
    emit('R2', 'rc--', 'R2 将 rc 由 1 减为 0，已无读者。', 8);
    rw = 1; owner = '空闲'; w1 = '就绪（被唤醒）'; waitW = '空';
    emit('R2', 'V(rw)', '因为 rc == 0，R2 执行 V(rw)：rw 由 0 变为 1，释放共享区并唤醒阻塞的写者 W1。', 9);
    mutexR = 1; r2 = '已离开';
    emit('R2', 'V(mutex)', 'R2 释放保护锁并离开。', 10);
    rw = 0; w1 = '写中'; owner = '写者 W1';
    emit('W1', 'P(rw)', 'W1 被唤醒后重试 P(rw)：rw 由 1 变为 0，成功获得独占访问权。', 15);
    emit('W1', 'write()', 'W1 独占共享区进行写操作，此时没有其他读者或写者能进入。', 16);
    rw = 1; owner = '空闲'; w1 = '已完成';
    emit('W1', 'V(rw)', 'W1 执行 V(rw)：rw 恢复为 1，释放共享区，后续读者或写者可以进入。', 17);
    emit(null, '演示结束', '演示结束。要点：mutex 保护 rc 的原子性；第一个读者 P(rw)、最后一个读者 V(rw)；写者用 P(rw)/V(rw) 独占。', -1);
    return out;
  }

  /* ---------------- 哲学家进餐 ---------------- */
  function simPH() {
    var names = ['P0', 'P1', 'P2', 'P3', 'P4'];
    var st = ['思考', '思考', '思考', '思考', '思考'];
    var chop = [null, null, null, null, null]; // chop[i] 由哲学家 i 持有（位于 Pi 与 P(i+1)%5 之间）
    var room = 4, waitRoom = '空', out = [];
    function emit(who, op, desc, line) {
      var cks = names.map(function (_, i) {
        var l = chop[i] === i ? '●' : '○', r = chop[(i + 1) % 5] === i ? '●' : '○';
        return l + r;
      }).join(' ');
      out.push({
        mode: 'ph', who: who, op: op, desc: desc, line: line,
        st: st.slice(), chop: chop.slice(), room: room, waitRoom: waitRoom,
        stat: [
          ['room（进门名额）', room, '初值 4：最多四人同时拿筷子'],
          ['等待 room', waitRoom, '在 room 上阻塞的哲学家'],
          ['哲学家状态', st.map(function (s, i) { return names[i] + ':' + s; }).join('  '), '思考 / 饥饿 / 等待筷子 / 进餐'],
          ['筷子占用（左+右）', cks, '● 表示被该哲学家持有'],
          ['当前操作', names[who] + ' · ' + op, '破坏环形等待，避免死锁']
        ]
      });
    }
    emit(-1, '初始状态', '初始时五位哲学家都在思考，五根筷子空闲。若允许五人同时各拿一根左筷，就会形成环形等待而死锁；这里用信号量 room（初值 4）限制同时拿筷子的人数。', 2);
    room = 3; st[0] = '饥饿';
    emit(0, 'P(room)', 'P0 感到饥饿，执行 P(room)：room 由 4 减为 3，获得进门名额。', 4);
    chop[0] = 0;
    emit(0, '拿左筷 c0', 'P0 拿起左边的筷子 c0。', 5);
    chop[1] = 0; st[0] = '进餐';
    emit(0, '拿右筷 c1', 'P0 拿起右边的筷子 c1，两根筷子齐全，开始进餐。', 6);
    room = 2; st[1] = '饥饿';
    emit(1, 'P(room)', 'P1 饥饿，执行 P(room)：room 由 3 减为 2。', 4);
    st[1] = '等待筷子';
    emit(1, '拿左筷 c1 失败', 'P1 的左筷 c1 被 P0 持有，只能持名额等待，状态为"等待筷子"。', 5);
    room = 1; st[2] = '饥饿';
    emit(2, 'P(room)', 'P2 饥饿，执行 P(room)：room 由 2 减为 1。', 4);
    chop[2] = 2; chop[3] = 2; st[2] = '进餐';
    emit(2, '拿两根筷子', 'P2 拿到 c2 与 c3，开始进餐。此时 P0、P2 两人进餐。', 6);
    room = 0; st[3] = '饥饿';
    emit(3, 'P(room)', 'P3 饥饿，执行 P(room)：room 由 1 减为 0，第四人进门。', 4);
    st[3] = '等待筷子';
    emit(3, '拿左筷 c3 失败', 'P3 的左筷 c3 被 P2 持有，等待。它虽持有 room 名额，但还没拿到任何筷子。', 5);
    st[4] = '阻塞(room)'; waitRoom = 'P4';
    emit(4, 'P(room) 阻塞', '关键一步：P4 饥饿时 room 已为 0，执行 P(room) 失败并阻塞在 room 上，一根筷子也没拿到。环形等待链无法闭合，因此不会死锁。', 4);
    chop[0] = null; chop[1] = null; st[0] = '思考';
    emit(0, '放下筷子', 'P0 进餐完毕，放下 c0 与 c1，回到思考状态。', 8);
    room = 1; waitRoom = '空'; st[4] = '饥饿（被唤醒）';
    emit(0, 'V(room)', 'P0 执行 V(room)：room 由 0 变为 1，唤醒阻塞在 room 上的 P4。', 9);
    room = 0; st[4] = '饥饿';
    emit(4, '重试 P(room)', 'P4 被唤醒后重试 P(room)：room 1→0，重新获得进门名额。', 4);
    chop[4] = 4; chop[0] = 4; st[4] = '进餐';
    emit(4, '拿两根筷子', 'P4 拿到 c4 与 c0（P0 已放下 c0），开始进餐。', 6);
    chop[2] = null; chop[3] = null; st[2] = '思考';
    emit(2, '放下筷子', 'P2 进餐完毕，放下 c2 与 c3。', 8);
    room = 1;
    emit(2, 'V(room)', 'P2 执行 V(room)：room 由 0 变为 1。', 9);
    chop[3] = 3; st[3] = '等待筷子';
    emit(3, '拿到左筷 c3', 'P3 拿到刚刚空闲的 c3，但右筷 c4 仍被 P4 持有，继续等待。', 6);
    chop[1] = 1; chop[2] = 1; st[1] = '进餐';
    emit(1, '拿两根筷子', 'P1 拿到 c1 与 c2（都已空闲），开始进餐。', 6);
    chop[4] = null; chop[0] = null; st[4] = '思考';
    emit(4, '放下筷子', 'P4 进餐完毕，放下 c4 与 c0。', 8);
    room = 2;
    emit(4, 'V(room)', 'P4 执行 V(room)：room 由 1 变为 2。', 9);
    chop[4] = 3; st[3] = '进餐';
    emit(3, '拿到右筷 c4', 'P3 拿到空闲的 c4，两根筷子齐全，开始进餐。', 6);
    chop[1] = null; chop[2] = null; st[1] = '思考';
    emit(1, '放下筷子', 'P1 进餐完毕，放下 c1 与 c2。', 8);
    room = 3;
    emit(1, 'V(room)', 'P1 执行 V(room)：room 由 2 变为 3。', 9);
    chop[3] = null; chop[4] = null; st[3] = '思考';
    emit(3, '放下筷子', 'P3 进餐完毕，放下 c3 与 c4。', 8);
    room = 4;
    emit(3, 'V(room)', 'P3 执行 V(room)：room 恢复初值 4。五位哲学家都顺利完成进餐，全过程没有死锁。', 9);
    emit(-1, '演示结束', '演示结束。room 初值 4 保证不可能出现"五人各持一根筷子互相等待"的环形链，这是通过破坏"循环等待"条件来预防死锁。', -1);
    return out;
  }

  /* ---------------- 渲染 ---------------- */
  function renderPC(s) {
    el.pcStage.hidden = false; el.rwStage.hidden = true; el.phStage.hidden = true;
    function setTh(node, name, state, block, extra) {
      node.className = 'b23-th' + (state === '运行' ? ' run' : '') + (state === '阻塞' ? ' block' : '');
      node.innerHTML = '<div class="tt">' + name + '</div><div class="ts">状态：<b>' + stateText(state, block) + '</b>' + extra + '</div>' +
        (block ? '<div class="tw">等待队列：' + block + '</div>' : '');
    }
    setTh(el.prod, '生产者 Producer', s.pState, s.pBlock, s.pHold ? '<div class="tw">正持有 mutex，处于临界区</div>' : '');
    setTh(el.cons, '消费者 Consumer', s.cState, s.cBlock, s.cHold ? '<div class="tw">正持有 mutex，处于临界区</div>' : '');
    el.buffer.innerHTML = s.buf.map(function (v, i) {
      return '<div class="b23-slot' + (v ? ' full' : '') + (s.slot === i ? ' hot' : '') + '"><span class="ix">槽 ' + i + '</span>' +
        '<span class="prod">' + (v || '空') + '</span></div>';
    }).join('');
    el.inout.textContent = 'in = ' + s.in + ' , out = ' + s.out + '　|　当前操作：' + s.op;
    function sem(node, label, val, waitList, hot) {
      node.className = 'b23-sem' + (hot ? ' hot' : '');
      node.innerHTML = label + '<b>' + val + '</b><span class="q">等待队列：' + q(waitList) + '</span>';
    }
    sem(el.semEmpty, 'empty ', s.empty, s.wait.empty, s.hotSem === 'empty');
    sem(el.semFull, 'full ', s.full, s.wait.full, s.hotSem === 'full');
    sem(el.semMutex, 'mutex ', s.mutex, s.wait.mutex, s.hotSem === 'mutex');
    el.produced.textContent = s.produced;
    el.consumed.textContent = s.consumed;
    el.pcCode.innerHTML = codeHtml(PC_CODE, s.line);
    el.statHead.innerHTML = '<tr><th>项目</th><th>当前值 / 状态</th><th>说明</th></tr>';
  }
  function renderRW(s) {
    el.pcStage.hidden = true; el.rwStage.hidden = false; el.phStage.hidden = true;
    el.rc.textContent = s.rc; el.rwSem.textContent = s.rw; el.mutexSem.textContent = s.mutexR;
    el.rwOwner.textContent = s.owner;
    el.rwReaders.innerHTML = '<div class="tt">读者 Readers</div><div class="ts">R1：<b>' + s.r1 + '</b>　R2：<b>' + s.r2 + '</b></div>';
    el.rwReaders.className = 'b23-th' + (s.who === 'R1' || s.who === 'R2' ? ' run' : '');
    el.rwWriter.innerHTML = '<div class="tt">写者 Writer</div><div class="ts">W1：<b>' + s.w1 + '</b></div>';
    el.rwWriter.className = 'b23-th' + (s.w1 === '阻塞' ? ' block' : '') + (s.who === 'W1' ? ' run' : '');
    el.rwWait.textContent = '等待 rw 的队列：' + s.waitW;
    el.rwCode.innerHTML = codeHtml(RW_CODE, s.line);
    el.statHead.innerHTML = '<tr><th>项目</th><th>当前值 / 状态</th><th>说明</th></tr>';
  }
  function renderPH(s) {
    el.pcStage.hidden = true; el.rwStage.hidden = true; el.phStage.hidden = false;
    el.phRoom.textContent = s.room;
    el.phWait.textContent = s.waitRoom;
    el.phTable.innerHTML = s.st.map(function (state, i) {
      var cls = state.indexOf('进餐') >= 0 ? 'eat' : (state.indexOf('等待') >= 0 || state.indexOf('阻塞') >= 0 ? 'wait' : (state === '思考' ? 'think' : 'hungry'));
      var l = s.chop[i] === i, r = s.chop[(i + 1) % 5] === i;
      return '<div class="b23-p ' + cls + '"><div class="nm">P' + i + (s.who === i ? ' ▶' : '') + '</div>' +
        '<div class="st">' + state + '</div><div class="ck">左<span class="b23-chop' + (l ? ' on' : '') + '"></span>' +
        '右<span class="b23-chop' + (r ? ' on' : '') + '"></span></div></div>';
    }).join('');
    el.phCode.innerHTML = codeHtml(PH_CODE, s.line);
    el.statHead.innerHTML = '<tr><th>项目</th><th>当前值 / 状态</th><th>说明</th></tr>';
  }

  function render() {
    if (!steps.length) return;
    var s = steps[idx];
    var qc = root.querySelector('.quantum-ctrl');
    if (qc) qc.hidden = mode !== 'pc';
    el.modeName.textContent = '经典问题：' + (mode === 'pc' ? '生产者-消费者' : mode === 'rw' ? '读者-写者' : '哲学家进餐') +
      (mode === 'pc' ? '　|　缓冲区 N = ' + N : '');
    el.stepCur.textContent = idx + 1;
    el.stepTotal.textContent = steps.length;
    el.desc.textContent = s.desc;
    if (s.mode === 'pc') renderPC(s);
    else if (s.mode === 'rw') renderRW(s);
    else renderPH(s);
    el.statBody.innerHTML = s.stat.map(function (r) {
      return '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>';
    }).join('');
    el.prev.disabled = idx === 0;
    el.next.disabled = idx === steps.length - 1;
  }

  function rebuild() {
    steps = mode === 'pc' ? simPC() : (mode === 'rw' ? simRW() : simPH());
    idx = 0;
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
    }, 950 / speed);
  }

  root.querySelectorAll('.algo-tab[data-sim]').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.algo-tab[data-sim]').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      mode = b.getAttribute('data-sim');
      stop(); rebuild();
    });
  });
  el.n.addEventListener('input', function () {
    N = parseInt(this.value, 10);
    el.nVal.textContent = N;
    stop(); rebuild();
  });
  el.play.addEventListener('click', play);
  el.prev.addEventListener('click', function () { stop(); if (idx > 0) { idx--; render(); } });
  el.next.addEventListener('click', function () { stop(); if (idx < steps.length - 1) { idx++; render(); } });
  el.reset.addEventListener('click', function () { stop(); idx = 0; render(); });
  root.querySelectorAll('.speed-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.speed-btn').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      speed = parseFloat(b.getAttribute('data-speed'));
      if (timer) { stop(); play(); }
    });
  });

  rebuild();
})();
