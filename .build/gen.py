# -*- coding: utf-8 -*-
"""把各知识点内容数据套入统一模板，生成 48 个静态子页面。
目录与链接定义集中在此，便于后续更新。"""
import os, io, sys, re, json

try:
    import data_campus
    CAMPUS_IMAGES = list(data_campus.IMAGES)
except Exception:
    CAMPUS_IMAGES = []

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)))

# 章节信息
CHAP = {
    1: ("操作系统概述", "Operating System Overview"),
    2: ("进程管理", "Process Management"),
    3: ("内存管理", "Memory Management"),
    4: ("文件管理", "File Management"),
    5: ("I/O 管理", "I/O Management"),
}

# 16 个核心知识点: id -> (章, 标题, 一句话说明)
TOPICS = [
    ("ch1-1", 1, "操作系统的基本概念与特征", "并发、共享、虚拟、异步四大特征与五大功能"),
    ("ch1-2", 1, "操作系统的发展与分类", "从手工操作到批处理、分时、实时及网络分布式系统"),
    ("ch1-3", 1, "程序运行环境", "内核态/用户态、中断异常、系统调用、链接与装入"),
    ("ch1-4", 1, "操作系统结构、引导与虚拟机", "内核结构、系统引导流程与虚拟机原理"),
    ("ch2-1", 2, "进程与线程", "进程概念、状态转换、线程实现与进程间通信"),
    ("ch2-2", 2, "CPU 调度与上下文切换", "调度层次、评价指标、经典调度算法与切换机制"),
    ("ch2-3", 2, "同步与互斥", "临界区、信号量、锁、条件变量与经典同步问题"),
    ("ch2-4", 2, "死锁", "死锁必要条件、预防、避免、检测与解除"),
    ("ch3-1", 3, "内存管理基础", "地址重定位、连续分配、分页、分段与段页式"),
    ("ch3-2", 3, "虚拟内存管理", "请求分页、页面置换、页框分配与抖动工作集"),
    ("ch4-1", 4, "文件系统基础", "文件概念、操作、逻辑与物理结构、共享与保护"),
    ("ch4-2", 4, "目录", "目录结构、目录操作与硬链接/软链接"),
    ("ch4-3", 4, "文件系统实现", "外存布局、空闲空间管理、VFS 与挂载"),
    ("ch5-1", 5, "I/O 基础与控制方式", "设备分类、四种 I/O 控制方式与软件层次"),
    ("ch5-2", 5, "设备独立软件", "缓冲管理、设备分配回收与 SPOOLing 假脱机"),
    ("ch5-3", 5, "外存管理与磁盘调度", "磁盘结构、格式化分区、调度算法与 SSD"),
]

# ch1-2 的第五个一级标签改名（该页为「操作系统发展」，其余页仍为「真实系统实现」）
SHIXIAN_LABEL_OVERRIDE = {"ch1-2": "操作系统发展"}

# 所有页面类型的全称（用于标题与面包屑）
TYPE_LABELS = {
    "exercise": "书后习题",
    "zhenti": "历年真题",
    "detail": "知识点讲解",
    "viz": "可视化演示",
    "extend": "知识点扩展",
    "shixian": "真实系统实现",
}

# 一级标签（唯一的标签层）：主要内容内含核心知识点/讲解/参考资料
MAIN_TABS = [
    ("content",  "主要内容"),
    ("viz",      "可视化演示"),
    ("exercise", "书后习题"),
    ("zhenti",   "历年真题"),
    ("extend",   "知识点扩展"),
    ("shixian",  "真实系统实现"),
]
VIZ_TOPICS = set(t[0] for t in TOPICS)

IDX = {t[0]: i for i, t in enumerate(TOPICS)}

def path_of(tid):
    return os.path.join(ROOT, "topics", tid)

def pager_html(tid):
    i = IDX[tid]
    res = ['<div class="pager">']
    if i > 0:
        pid = TOPICS[i-1][0]; ptitle = TOPICS[i-1][2]
        res.append('<a href="../%s/index.html"><span class="d">← 上一知识点</span><span class="t">%s</span></a>' % (pid, ptitle))
    else:
        res.append('<a href="../../index.html"><span class="d">← 返回</span><span class="t">大纲首页</span></a>')
    if i < len(TOPICS)-1:
        nid = TOPICS[i+1][0]; ntitle = TOPICS[i+1][2]
        res.append('<a class="nx" href="../%s/index.html"><span class="d">下一知识点 →</span><span class="t">%s</span></a>' % (nid, ntitle))
    else:
        res.append('<a class="nx" href="../../index.html"><span class="d">返回 →</span><span class="t">大纲首页</span></a>')
    res.append('</div>')
    return "".join(res)

def topic_numbers():
    """知识点在侧栏中的编号：1.1 / 1.2 / … / 2.1 …"""
    nums, cnt = {}, {}
    for t in TOPICS:
        c = t[1]
        cnt[c] = cnt.get(c, 0) + 1
        nums[t[0]] = "%d.%d" % (c, cnt[c])
    return nums

def side_html(tid):
    """全站共用左侧常驻菜单：分章列出 16 个知识点。
    点任意知识点都落在该页默认的「主要内容」。"""
    nums = topic_numbers()
    suffix = ""
    parts = ['<aside class="side" id="side">']
    parts.append('<div class="side-head">')
    parts.append('<a class="side-brand" href="../../index.html"><b>408</b>'
                 '<span class="bt"><span>操作系统</span><i>16 个核心知识点</i></span></a>')
    parts.append('<button type="button" class="side-close" id="sideClose" '
                 'aria-label="关闭菜单">×</button>')
    parts.append('</div>')
    parts.append('<nav class="side-nav">')
    cur = None
    for t in TOPICS:
        if t[1] != cur:
            cur = t[1]
            parts.append('<div class="side-ch"><em>%02d</em>%s</div>' % (cur, CHAP[cur][0]))
        on = (t[0] == tid)
        parts.append('<a class="side-item%s" href="../%s/index.html%s"%s>'
                     '<span class="side-no">%s</span><span>%s</span></a>'
                     % (" on" if on else "", t[0], suffix,
                        ' aria-current="true"' if on else "",
                        nums[t[0]], t[2]))
    parts.append('</nav>')
    parts.append('<div class="side-foot"><a href="../../index.html">← 返回大纲首页</a></div>')
    parts.append('</aside>')
    return "".join(parts)

# OS 系统名 -> 标签 key / 显示名
OS_KEYS = [
    ("linux",   "Linux",      ("linux",)),
    ("windows", "Windows",    ("windows", "win")),
    ("harmony", "HarmonyOS",  ("harmony", "harmonyos", "鸿蒙")),
    ("android", "Android",    ("android",)),
    ("macos",   "macOS",      ("macos", "mac os")),
]

def _os_key(head):
    """根据小节标题判断所属系统（只看 '·' 前的系统名，避免正文里的其他系统名干扰）"""
    name = head.split('·')[0].strip().lower()
    for key, disp, names in OS_KEYS:
        for n in names:
            if n == name or n in name:
                return key
    return None

def to_tabs(body):
    """把实现页正文里的静态 osbar + 各系统小节，转换成可切换标签结构。
    采用「原位包裹」策略：不移动/删除任何原文字符，只在关键位置插入标签与面板的
    开合标签，因此原文的 div 平衡（含 note/trap 提示框）原样保留。"""
    matches = list(re.finditer(r'<h3 class="sub">([^<]*?)</h3>', body))
    if not matches:
        return body, False

    # 按出现顺序记录每个 h3 的系统 key
    keys = []
    for m in matches:
        k = _os_key(m.group(1).strip())
        keys.append(k)
    if not any(keys):
        return body, False

    ordered = [k for k in keys if k]
    first_key = ordered[0]

    # 1) 生成标签条 HTML
    tabs = ['<nav class="tabbar tabbar-os" role="tablist">']
    for key, disp, _ in OS_KEYS:
        if key not in ordered: continue
        on = ' on' if key == first_key else ''
        sel = 'true' if key == first_key else 'false'
        tabs.append('<button type="button" class="tab%s" data-os="%s" role="tab" aria-selected="%s">%s</button>' % (on, key, sel, disp))
    tabs.append('</nav>')

    # 2) 逐个 h3 原位包裹：在每个 h3 前插入 </div>（关闭上一 pane），
    #    并把 h3 替换为 <div class="os-pane ..."> + h3。
    # 用从后往前的替换避免位置偏移。
    pieces = []
    prev = 0
    for i, m in enumerate(matches):
        key = keys[i]
        pieces.append(body[prev:m.start()])
        open_pane = ''
        if key:
            on = ' on' if key == first_key else ''
            open_pane = '<div class="os-pane%s" data-os="%s" role="tabpanel">' % (on, key)
        # 关闭上一个 pane
        close_prev = '</div>' if any(keys[:i]) and key else ''
        pieces.append(close_prev + open_pane + m.group(0))
        prev = m.end()
    pieces.append(body[prev:])
    result = ''.join(pieces)

    # 3) 补上最后一个 pane 的闭合（插在 body 末尾 panel 的 </div> 之前）
    last_close = result.rfind('</div>')
    if last_close >= 0:
        result = result[:last_close] + '</div>\n' + result[last_close:]

    # 4) 在旧 osbar 位置（或其后）插入标签条；删除旧 osbar
    result = re.sub(r'<div class="osbar">.*?</div>', '', result, count=1, flags=re.S)
    anchor = '<h2 class="sec">'
    pos = result.find(anchor)
    if pos >= 0:
        line_end = result.find('</h2>', pos)
        result = result[:line_end+5] + '\n' + '\n'.join(tabs) + '\n<div class="os-board">' + result[line_end+5:]
        # 在倒数第二个 </div> 前关闭 os-board（panel 闭合之前）
        # 现在结构: ... </h2>[tabs][board open]...[pane内容][pane close]...</div>(panel)
        last_div = result.rfind('</div>')
        result = result[:last_div] + '</div>\n' + result[last_div:]

    return result, True

def tabs_bar(tid=None):
    out = ['<nav class="tabbar tabbar-main" role="tablist">']
    for i, (key, label) in enumerate(MAIN_TABS):
        if key == "shixian" and tid in SHIXIAN_LABEL_OVERRIDE:
            label = SHIXIAN_LABEL_OVERRIDE[tid]
        out.append('<button type="button" class="tab%s" data-tab="%s" role="tab" '
                   'aria-selected="%s">%s</button>'
                   % (" on" if i == 0 else "", key, "true" if i == 0 else "false", label))
    out.append('</nav>')
    return "".join(out)


def relabel(body, label):
    """把内容块自带的 <h2 class="sec">X · Y</h2> 改成「label · Y」；没有 h2 就补一个。"""
    m = re.search(r'<h2 class="sec">(.*?)</h2>', body, re.S)
    if not m:
        return '<h2 class="sec">%s</h2>\n%s' % (label, body)
    old = m.group(1)
    tail = old.split(' · ', 1)[1] if ' · ' in old else ''
    new = label + (' · ' + tail if tail else '')
    return body.replace(m.group(0), '<h2 class="sec">%s</h2>' % new, 1)


def refs_panel(items):
    rows = []
    for title, url, desc in items:
        rows.append('<li class="ref-item">'
                    '<a class="ref-t" href="%s" target="_blank" rel="noopener">%s</a>'
                    '<a class="ref-u" href="%s" target="_blank" rel="noopener">%s</a>'
                    '%s</li>' % (url, title, url, url,
                                 '<p class="ref-d">%s</p>' % desc if desc else ''))
    return ('<div class="panel"><h2 class="sec">参考资料</h2>'
            '<ul class="ref-list">%s</ul></div>' % "".join(rows))


def hero_bg_html():
    """页头右上角校园背景层（纯 CSS 背景，左侧与标题处渐隐）。"""
    if not CAMPUS_IMAGES:
        return ""
    src = "../../" + CAMPUS_IMAGES[0]
    return '<div class="hero-bg" id="heroBg" style="background-image:url(\'%s\')"></div>' % src


def campus_scripts_html():
    """注入图片清单与轮换脚本；无图片时静默跳过。"""
    if not CAMPUS_IMAGES:
        return ""
    return ('<script>window.CAMPUS_IMAGES=%s;</script>\n'
            '<script src="../../assets/hero-bg.js" defer></script>'
            % json.dumps(CAMPUS_IMAGES, ensure_ascii=False))


def build_page(tid, chap_no, title, lead, bodies):
    core, detail, viz, extend, exercise, zhenti, shixian, refs = bodies
    chap_name, chap_en = CHAP[chap_no]
    crumb = ('<div class="crumb"><a href="../../index.html">大纲首页</a><span class="sep">/</span>'
             '<span class="cur">第%d章 %s</span><span class="sep">/</span>'
             '<span class="cur">%s</span></div>') % (chap_no, chap_name, title)

    # 主要内容 = 核心知识点 + 知识点讲解 + 参考资料（三段纵向排列）
    content = ('<div class="panel core"><h2 class="sec">核心知识点</h2>%s</div>' % core
               + relabel(detail, "知识点讲解")
               + refs)

    panes = ['<div class="tabpane on" data-pane="content">%s</div>' % content,
             '<div class="tabpane" data-pane="viz" data-script="../../assets/viz_%s.js">%s</div>' % (tid, viz),
             '<div class="tabpane" data-pane="exercise">%s</div>' % exercise,
             '<div class="tabpane" data-pane="zhenti">%s</div>' % zhenti,
             '<div class="tabpane" data-pane="extend">%s</div>' % relabel(extend, "知识点扩展"),
             '<div class="tabpane" data-pane="shixian">%s</div>' % shixian]

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · 408 操作系统</title>
<link rel="stylesheet" href="../../assets/common.css">
<link rel="stylesheet" href="../../assets/sidebar.css">
<link rel="stylesheet" href="../../assets/viz.css">
<link rel="stylesheet" href="../../assets/annotate.css">
%s
</head>
<body>
<div class="shell">
%s
<div class="main-col">
<header class="hero">%s<div class="hero-inner">
%s
<span class="eyebrow">第%d章 · %s</span>
<h1>%s</h1>
<p class="lead">%s</p>
</div></header>
<div class="wrap">
%s
%s
%s
</div>
<footer>408 统考 · 操作系统 · %s</footer>
</div>
</div>
<div class="side-mask" id="sideMask"></div>
<button type="button" class="side-btn" id="sideBtn">☰ 目录</button>
<script src="../../assets/sidebar.js" defer></script>
<script src="../../assets/tabs.js" defer></script>
%s
<div class="vid-modal" id="vidModal" hidden role="dialog" aria-label="视频播放">
  <div class="vid-modal-box">
    <button class="vid-modal-x" id="vidClose" type="button" aria-label="关闭视频">×</button>
    <video id="vidPlayer" controls playsinline preload="metadata"></video>
  </div>
</div>
<script>
(function(){
  var modal = document.getElementById('vidModal');
  if (!modal) return;
  var player = document.getElementById('vidPlayer');
  function close(){
    modal.hidden = true; player.pause();
    player.removeAttribute('src'); player.load();
  }
  function open(src){
    player.src = src; modal.hidden = false; player.play().catch(function(){});
  }
  document.querySelectorAll('.inline-vbtn').forEach(function(btn){
    btn.addEventListener('click', function(e){
      e.stopPropagation(); open(btn.getAttribute('data-video'));
    });
  });
  document.getElementById('vidClose').addEventListener('click', close);
  modal.addEventListener('click', function(e){ if (e.target === modal) close(); });
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape' && !modal.hidden) close();
  });
})();
</script>
<div class="img-peek" id="imgPeek" aria-hidden="true"><img alt=""></div>
<script>
(function(){
  var peek = document.getElementById('imgPeek');
  if (!peek) return;
  var img = peek.querySelector('img');
  var targets = document.querySelectorAll('.hover-img');
  if (!targets.length) return;
  var cur = null, lx = 0, ly = 0, raf = 0;

  function place(x, y){
    var vw = window.innerWidth, vh = window.innerHeight;
    var w = peek.offsetWidth, h = peek.offsetHeight;
    var pad = 12;
    var left = x + 16;
    if (left + w + pad > vw) left = x - w - 16;
    if (left < pad) left = pad;
    var top = y + 18;
    if (top + h + pad > vh) top = y - h - 14;
    // 上下都放不下时收进视口，保证整张图可见
    if (top + h > vh - pad) top = Math.max(pad, vh - h - pad);
    if (top < pad) top = pad;
    peek.style.left = Math.round(left) + 'px';
    peek.style.top = Math.round(top) + 'px';
  }
  function schedule(){ if (raf) return; raf = requestAnimationFrame(function(){ raf = 0; place(lx, ly); }); }
  function show(el, x, y){
    var src = el.getAttribute('data-img');
    if (!src) return;
    lx = x; ly = y;
    if (cur !== el){
      cur = el;
      img.alt = el.getAttribute('data-img-alt') || el.textContent.trim();
      img.src = src;
    }
    peek.classList.add('on');
    place(x, y);
    requestAnimationFrame(function(){ if (cur === el) place(lx, ly); });
  }
  function hide(){ peek.classList.remove('on'); }

  targets.forEach(function(el){
    el.addEventListener('mouseenter', function(e){ show(el, e.clientX, e.clientY); });
    el.addEventListener('mousemove', function(e){
      if (cur !== el) return;
      lx = e.clientX; ly = e.clientY; schedule();
    });
    el.addEventListener('mouseleave', hide);
    el.addEventListener('focus', function(){
      var r = el.getBoundingClientRect(); show(el, r.left, r.bottom);
    });
    el.addEventListener('blur', hide);
  });
  // 触摸设备没有 hover：点一下显示，再点收起
  if (window.matchMedia && window.matchMedia('(hover: none)').matches){
    targets.forEach(function(el){
      el.addEventListener('click', function(){
        if (cur === el && peek.classList.contains('on')) { hide(); return; }
        var r = el.getBoundingClientRect(); show(el, r.left + r.width / 2, r.bottom);
      });
    });
  }
  // 图片解码完成前浮层高度未知，加载后按鼠标位置立即重算一次
  img.addEventListener('load', function(){
    if (!cur) return;
    place(lx, ly);
    requestAnimationFrame(function(){ if (cur) place(lx, ly); });
  });
  window.addEventListener('scroll', function(){ if (peek.classList.contains('on')) hide(); }, true);
})();
</script>
<script src="../../assets/annotate.js"></script>
</body>
</html>
""" % (title,
       ('<link rel="stylesheet" href="../../assets/evolution.css">' if tid == "ch1-2" else ""),
       side_html(tid), hero_bg_html(), crumb, chap_no, chap_name, title, lead,
       tabs_bar(tid), "\n".join(panes), pager_html(tid), campus_scripts_html(), title)
    return html


def history_html():
    """ch1-2 专用：按年代浏览计算机发展史图片，风格与知识点页一致。"""
    import html as _html
    import data_history

    stages = data_history.STAGES
    ids = [s["id"] for s in stages]

    chips = "".join(
        '<a class="hist-chip" href="#%s">%s</a>'
        % (_html.escape(s["id"], quote=True), _html.escape(s["name"]))
        for s in stages)

    sections = []
    for i, s in enumerate(stages):
        prev_s = stages[i - 1] if i > 0 else None
        next_s = stages[i + 1] if i < len(stages) - 1 else None
        nav = ['<div class="hist-nav">']
        if prev_s:
            nav.append('<a href="#%s"><span class="d">← 上一阶段</span><span class="t">%s</span></a>'
                       % (_html.escape(prev_s["id"], quote=True), _html.escape(prev_s["name"])))
        if next_s:
            nav.append('<a class="nx" href="#%s"><span class="d">下一阶段 →</span><span class="t">%s</span></a>'
                       % (_html.escape(next_s["id"], quote=True), _html.escape(next_s["name"])))
        nav.append('</div>')
        context = "".join("<p>%s</p>" % p for p in s["context"])

        groups = []
        for im in sorted(s["images"], key=lambda x: (x["year"], x["source"])):
            if not groups or groups[-1][0] != im["decade"]:
                groups.append((im["decade"], []))
            groups[-1][1].append(im)
        gallery = []
        for decade, imgs in groups:
            cards = []
            for im in imgs:
                path = _html.escape("../../" + im["image"], quote=True)
                cap = _html.escape(im["caption"])
                cards.append("""<figure class="hist-card" tabindex="0"
  data-full="%s" data-cap="%s">
  <img src="%s" alt="%s" loading="lazy">
  <figcaption><span class="hist-year">%d</span>%s</figcaption>
</figure>""" % (path, _html.escape(im["caption"], quote=True), path,
               _html.escape(im["caption"], quote=True), im["year"], cap))
            gallery.append('<h3 class="hist-decade">%d 年代 <small>%d 张</small></h3><div class="hist-grid">%s</div>'
                           % (decade, len(imgs), "".join(cards)))

        sections.append("""<section class="panel hist-stage%s" data-stage="%s">
<h2 class="sec">%s</h2>
<div class="hist-context">%s</div>
<div class="hist-gallery">%s</div>
%s
</section>""" % (
            " on" if i == 0 else "", _html.escape(s["id"], quote=True),
            _html.escape(s["name"]), context, "".join(gallery), "".join(nav)))

    script = """<script>
(function(){
  var ids = %s;
  var names = %s;
  function show(){
    var k = (location.hash || '').replace('#','');
    if (ids.indexOf(k) < 0) k = ids[0];
    document.querySelectorAll('.hist-stage').forEach(function(el){
      el.classList.toggle('on', el.getAttribute('data-stage') === k);
    });
    document.querySelectorAll('.hist-chip').forEach(function(el){
      el.classList.toggle('on', el.getAttribute('href') === '#' + k);
    });
    var i = ids.indexOf(k);
    document.title = names[i] + ' · 计算机发展史 · 408 操作系统';
  }
  window.addEventListener('hashchange', show);

  var lb = document.getElementById('histLightbox');
  var lbImg = document.getElementById('histLbImg');
  var lbCap = document.getElementById('histLbCap');
  function openLb(card){
    lbImg.src = card.getAttribute('data-full');
    lbImg.alt = card.getAttribute('data-cap') || '';
    lbCap.textContent = card.getAttribute('data-cap') || '';
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
  }
  function closeLb(){
    lb.hidden = true;
    lbImg.src = '';
    document.body.style.overflow = '';
  }
  document.querySelectorAll('.hist-card').forEach(function(card){
    card.addEventListener('click', function(){ openLb(card); });
    card.addEventListener('keydown', function(e){
      if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); openLb(card); }
    });
  });
  document.getElementById('histLbClose').addEventListener('click', closeLb);
  lb.addEventListener('click', function(e){ if(e.target === lb) closeLb(); });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape' && !lb.hidden) closeLb();
  });

  show();
})();
</script>""" % (
        _html.escape(str(ids).replace("'", '"'), quote=False),
        _html.escape(str([s["name"] for s in stages]).replace("'", '"'), quote=False))

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>计算机发展史 · 408 操作系统</title>
<link rel="stylesheet" href="../../assets/common.css">
<link rel="stylesheet" href="../../assets/sidebar.css">
<link rel="stylesheet" href="../../assets/history.css">
<link rel="stylesheet" href="../../assets/annotate.css">
</head>
<body>
<div class="shell">
%s
<div class="main-col">
<header class="hero">%s<div class="hero-inner">
<div class="crumb"><a href="../../index.html">大纲首页</a><span class="sep">/</span><a href="index.html#content">第 1 章 · 操作系统概述</a><span class="sep">/</span><span class="cur">计算机发展史</span></div>
<span class="eyebrow">第 1 章 · 操作系统概述</span>
<h1>计算机发展史</h1>
</div></header>
<div class="wrap">
<a class="hist-back" href="index.html#content">← 返回「操作系统的发展与分类」</a>
<div class="hist-chips">%s</div>
%s
<div class="panel" style="text-align:center">
  <a class="hist-back subtle" href="index.html#content">← 返回知识点讲解</a>
  <a class="hist-back subtle" href="#" onclick="history.back();return false;">← 浏览器后退</a>
</div>
</div>
<footer>408 统考 · 操作系统 · 计算机发展史</footer>
</div>
</div>
<div class="side-mask" id="sideMask"></div>
<button type="button" class="side-btn" id="sideBtn">☰ 目录</button>
<script src="../../assets/sidebar.js" defer></script>
%s
<div class="hist-lightbox" id="histLightbox" hidden>
  <div class="hist-lb-box" role="dialog" aria-modal="true" aria-label="图片大图">
    <button type="button" class="hist-lb-close" id="histLbClose" aria-label="关闭">×</button>
    <img id="histLbImg" alt="">
    <p class="hist-lb-cap" id="histLbCap"></p>
  </div>
</div>
%s
<script src="../../assets/annotate.js"></script>
</body>
</html>
""" % (side_html("ch1-2"), hero_bg_html(), chips, "\n".join(sections),
       campus_scripts_html(), script)
    return html


def main():
    import data_core, data_detail, data_exam, data_shixian, data_refs

    exam_bodies = {}
    if os.path.exists(os.path.join(DATA, "data_exam_auto.py")):
        import data_exam_auto
        exam_bodies.update(data_exam_auto.BODIES)
    for k, v in data_exam.BODIES.items():
        exam_bodies.setdefault(k, v)

    extend_bodies = {}
    if os.path.exists(os.path.join(DATA, "data_extend.py")):
        import data_extend
        extend_bodies = data_extend.BODIES

    detail_bodies = dict(data_detail.BODIES)
    shixian_bodies = dict(data_shixian.BODIES)

    partsdir = os.path.join(DATA, "parts")
    if os.path.isdir(partsdir):
        import importlib.util
        for fn in sorted(os.listdir(partsdir)):
            if not fn.endswith(".py"):
                continue
            spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(partsdir, fn))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if fn.startswith("detail_"):
                detail_bodies.update(getattr(mod, "BODIES", {}))
            if fn.startswith("shixian_"):
                shixian_bodies.update(getattr(mod, "BODIES", {}))

    viz_bodies = {}
    if os.path.exists(os.path.join(DATA, "data_viz.py")):
        import data_viz
        viz_bodies.update(data_viz.BODIES)
    if os.path.isdir(partsdir):
        import importlib.util
        for fn in sorted(os.listdir(partsdir)):
            if fn.startswith("viz_") and fn.endswith(".py"):
                spec = importlib.util.spec_from_file_location(fn[:-3], os.path.join(partsdir, fn))
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                viz_bodies.update(getattr(mod, "BODIES", {}))

    exercise_bodies = {}
    if os.path.exists(os.path.join(DATA, "data_exercise.py")):
        import data_exercise
        exercise_bodies = data_exercise.BODIES

    mods = {"core": data_core.BODIES, "detail": detail_bodies, "viz": viz_bodies,
            "extend": extend_bodies, "exercise": exercise_bodies,
            "zhenti": exam_bodies, "shixian": shixian_bodies}

    count = 0
    missing = []
    for t in TOPICS:
        tid = t[0]
        bodies = []
        for key in ("core", "detail", "viz", "extend", "exercise", "zhenti", "shixian"):
            body = mods[key].get(tid)
            if not body and key != "exercise":
                missing.append(tid + "/" + key)
            if not body:
                body = ""
            if key == "shixian" and body:
                if tid == "ch1-2":
                    import data_evo2
                    body = data_evo2.render()
                else:
                    body, ok = to_tabs(body)
            bodies.append(body)
        refs = refs_panel(data_refs.REFS.get(tid, []))
        out = os.path.join(path_of(tid), "index.html")
        html = build_page(tid, t[1], t[2], t[3], bodies + [refs])
        io.open(out, "w", encoding="utf-8").write(html)
        count += 1

    if os.path.exists(os.path.join(DATA, "data_history.py")):
        out = os.path.join(path_of("ch1-2"), "history.html")
        io.open(out, "w", encoding="utf-8").write(history_html())
        print("generated: history.html")

    print("generated:", count)
    if missing:
        print("MISSING:", ", ".join(missing))
    else:
        print("ALL COMPLETE")

if __name__ == "__main__":
    main()
