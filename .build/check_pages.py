# -*- coding: utf-8 -*-
"""校验合并后的知识点页：标签结构、可视化脚本、参考资料、DOM id 匹配、JS 语法。"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIDS = ["ch1-1","ch1-2","ch1-3","ch1-4","ch2-1","ch2-2","ch2-3","ch2-4",
        "ch3-1","ch3-2","ch4-1","ch4-2","ch4-3","ch5-1","ch5-2","ch5-3"]

MAIN = ["主要内容", "可视化演示", "书后习题", "历年真题", "知识点扩展", "真实系统实现"]

issues = []
for tid in TIDS:
    hp = os.path.join(ROOT, "topics", tid, "index.html")
    jp = os.path.join(ROOT, "assets", "viz_%s.js" % tid)
    if not os.path.exists(hp):
        issues.append("%s: index.html 缺失" % tid); continue
    if not os.path.exists(jp):
        issues.append("%s: viz_%s.js 缺失" % (tid, tid)); continue
    h = open(hp, encoding="utf-8").read()
    j = open(jp, encoding="utf-8").read()

    # 一级标签（唯一一层）；ch1-2 的「真实系统实现」改名为「操作系统发展」
    labels = ["操作系统发展" if n == "真实系统实现" and tid == "ch1-2" else n for n in MAIN]
    for name in labels:
        if ('>%s</button>' % name) not in h:
            issues.append("%s: 缺一级标签 %s" % (tid, name))
    if 'tabbar-sub' in h or 'subpane' in h:
        issues.append("%s: 仍残留二级标签结构" % tid)
    # 面板
    for k in ("content", "viz", "exercise", "zhenti", "extend", "shixian"):
        if 'data-pane="%s"' % k not in h:
            issues.append("%s: 缺面板 %s" % (tid, k))
    # 书后习题：有内容的页面必须有折叠答案，且标签顺序在历年真题之前
    ex_pane = re.search(r'<div class="tabpane" data-pane="exercise">(.*?)</div>\s*<div class="tabpane" data-pane="zhenti">', h, re.S)
    if ex_pane:
        _ex = ex_pane.group(1)
        _qs = len(re.findall(r'class="exam ex-item"', _ex))
        if _qs:
            _ans = _ex.count('<details class="fold"><summary>参考答案</summary>')
            if _ans != _qs:
                issues.append("%s: 书后习题题目 %d 道，但收起答案 %d 处" % (tid, _qs, _ans))
            if '<span class="ex-no">' not in _ex:
                issues.append("%s: 书后习题缺题号" % tid)
            if '<h2 class="sec">习题' not in _ex:
                issues.append("%s: 书后习题标题不是「习题N」" % tid)
        for _img in re.findall(r'<img src="(\.\./\.\./media/exercise/[^"]+)"', _ex):
            if not os.path.exists(os.path.join(ROOT, _img.replace('../../', ''))):
                issues.append("%s: 书后习题插图缺失 %s" % (tid, _img))
    _tab_pos = h.find('data-tab="exercise"')
    _zt_pos = h.find('data-tab="zhenti"')
    if _tab_pos < 0 or (_zt_pos >= 0 and _tab_pos > _zt_pos):
        issues.append("%s: 书后习题标签未置于历年真题之前" % tid)
    # 主要内容内含三段
    for seg in ("核心知识点", "知识点讲解", "参考资料"):
        if ('<h2 class="sec">%s' % seg) not in h:
            issues.append("%s: 主要内容缺少「%s」" % (tid, seg))
    if 'ref-hint' in h:
        issues.append("%s: 参考资料提示语未删除" % tid)
    # 可视化：按需加载的脚本地址
    if 'data-pane="viz" data-script="../../assets/viz_%s.js"' % tid not in h:
        issues.append("%s: 可视化面板未指向 viz_%s.js" % (tid, tid))
    # 参考资料
    if h.count('class="ref-item"') < 3:
        issues.append("%s: 参考资料少于 3 条" % tid)
    # OS 标签（ch1-2 的第五面板已改为演化图，无 OS 子标签条）
    if tid != "ch1-2" and 'class="tabbar tabbar-os"' not in h:
        issues.append("%s: 缺操作系统标签条" % tid)
    # 正文内联视频：按钮需配套弹窗，视频文件必须存在
    if 'class="inline-vbtn"' in h:
        if 'id="vidModal"' not in h:
            issues.append("%s: 内联视频按钮缺少弹窗" % tid)
        for _src in re.findall(r'class="inline-vbtn"[^>]*?data-video="([^"]+)"', h):
            _vp = os.path.normpath(os.path.join(ROOT, "topics", tid, _src))
            if not os.path.exists(_vp):
                if _src.endswith("哲学家就餐.mp4"):
                    # 286 MB，超过 GitHub 单文件上限，未入库；见 README.md
                    print("  提示: %s 未入库（见 README.md），不计为错误" % _src)
                else:
                    issues.append("%s: 内联视频文件缺失 %s" % (tid, _src))
    # 文字悬停图片：需有浮层容器，图片文件必须存在
    if 'class="hover-img"' in h:
        if 'id="imgPeek"' not in h:
            issues.append("%s: 悬停图片缺少浮层容器" % tid)
        for _ip in re.findall(r'class="hover-img"[^>]*?data-img="([^"]+)"', h):
            _fp = os.path.normpath(os.path.join(ROOT, "topics", tid, _ip))
            if not os.path.exists(_fp):
                issues.append("%s: 悬停图片文件缺失 %s" % (tid, _ip))
    # JS 用到的 id 是否都在页面里
    ids = set(re.findall(r'id="([^"]+)"', h))
    used = set(re.findall(r"getElementById\(['\"]([^'\"]+)['\"]\)", j))
    miss = used - ids
    if miss:
        issues.append("%s: JS 引用了不存在的 id: %s" % (tid, sorted(miss)))
    # 语法
    r = subprocess.run(["node", "--check", jp], capture_output=True, text=True)
    if r.returncode != 0:
        issues.append("%s: JS 语法错误 %s" % (tid, r.stderr.strip()[:160]))

# ch1-2 的发展史图片浏览页
hp = os.path.join(ROOT, "topics", "ch1-2", "history.html")
idx = os.path.join(ROOT, "topics", "ch1-2", "index.html")
if not os.path.exists(hp):
    issues.append("ch1-2: history.html 缺失")
else:
    h = open(hp, encoding="utf-8").read()
    stages = re.findall(r'class="panel hist-stage[^"]*" data-stage="([^"]+)"', h)
    if len(stages) != 6:
        issues.append("ch1-2: 发展史阶段数 %d ≠ 6" % len(stages))
    imgs = re.findall(r'<img src="([^"]+)"', h)
    for img in imgs:
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(hp), img))):
            issues.append("ch1-2: 图片缺失 %s" % img)
    if h.count("index.html#content") < 2:
        issues.append("ch1-2: 发展史页缺少返回链接")
if os.path.exists(idx):
    h = open(idx, encoding="utf-8").read()
    n = h.count('class="hist-a"')
    if n < 6:
        issues.append("ch1-2: 时间轴可点击阶段 %d < 6" % n)
dhp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_history.py")
if os.path.exists(dhp):
    import sys as _sys
    _sys.path.insert(0, os.path.dirname(dhp))
    import data_history
    for s in data_history.STAGES:
        years = [im["year"] for im in s["images"]]
        if years != sorted(years):
            issues.append("ch1-2: %s 图片未按年代排序" % s["id"])
        if not years:
            issues.append("ch1-2: %s 阶段无图片" % s["id"])

# ch1-2 的操作系统发展演化图（纵向谱系）
import sys as _sys
_EVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_evo2.py")
if os.path.exists(_EVO):
    _sys.path.insert(0, os.path.dirname(_EVO))
    import data_evo2
    idx12 = os.path.join(ROOT, "topics", "ch1-2", "index.html")
    if os.path.exists(idx12):
        page = open(idx12, encoding="utf-8").read()
        if 'id="evoPop"' not in page or 'class="evo-svg"' not in page:
            issues.append("ch1-2: 演化图结构缺失")
        if 'id="evoVideoModal"' not in page or 'id="evoVideo"' not in page:
            issues.append("ch1-2: 视频弹窗结构缺失")
        import re as _re_v
        if 'class="evo-vbtns"' not in page or 'class="evo-vbtn"' not in page:
            issues.append("ch1-2: 播放图标组缺失")
        # 图标必须独立于节点组，否则悬停图标会弹出节点详情窗
        for _m in _re_v.finditer(r'<g class="evo-node[^"]*".*?</g>', page, _re_v.S):
            if 'evo-vbtn' in _m.group(0):
                issues.append("ch1-2: 播放图标嵌在节点组内（悬停会弹窗）")
                break
        if '>操作系统发展</button>' not in page:
            issues.append("ch1-2: 第五标签未改名")
        for n in data_evo2.NODES:
            if 'data-id="%s"' % n["id"] not in page:
                issues.append("ch1-2: 演化图缺节点 %s" % n["id"])
        for a, b, _, _ in data_evo2.LINKS:
            if 'data-a="%s" data-b="%s"' % (a, b) not in page:
                issues.append("ch1-2: 演化图缺连线 %s→%s" % (a, b))
    evodir = os.path.join(ROOT, "media", "evo")
    for n in data_evo2.NODES:
        if not os.path.exists(os.path.join(evodir, n["img"])):
            issues.append("ch1-2: 演化图配图缺失 %s" % n["img"])
        if not os.path.exists(os.path.join(evodir, n["logo"])):
            issues.append("ch1-2: 演化图 logo 缺失 %s" % n["logo"])
        if n.get("video"):
            if 'data-video="../../media/video/%s"' % n["video"] not in page:
                issues.append("ch1-2: 演化图视频按钮缺失 %s" % n["video"])
            if not os.path.exists(os.path.join(ROOT, "media", "video", n["video"])):
                issues.append("ch1-2: 演化图视频文件缺失 %s" % n["video"])
    # 内联脚本语法
    import re as _re, subprocess as _sp
    page = open(os.path.join(ROOT, "topics", "ch1-2", "index.html"), encoding="utf-8").read()
    blocks = _re.findall(r"<script>(.*?)</script>", page, _re.S)
    for b in blocks:
        if "var DATA =" in b:
            tmp = os.path.join(os.path.dirname(_EVO), "_evo_inline.js")
            open(tmp, "w", encoding="utf-8").write(b)
            r = _sp.run(["node", "--check", tmp], capture_output=True, text=True)
            if r.returncode != 0:
                issues.append("ch1-2: 演化图 JS 语法错误 %s" % r.stderr.strip()[:160])
            break

# 全站批注工具栏：资源、引用与四项功能
_ann_css = os.path.join(ROOT, "assets", "annotate.css")
_ann_js = os.path.join(ROOT, "assets", "annotate.js")
for _p in (_ann_css, _ann_js):
    if not os.path.exists(_p):
        issues.append("批注工具栏资源缺失 %s" % os.path.basename(_p))
for tid in TIDS:
    _p = os.path.join(ROOT, "topics", tid, "index.html")
    if not os.path.exists(_p):
        continue
    _h = open(_p, encoding="utf-8").read()
    if "assets/annotate.css" not in _h or "assets/annotate.js" not in _h:
        issues.append("%s: 未引入批注工具栏" % tid)
_hp = os.path.join(ROOT, "topics", "ch1-2", "history.html")
if os.path.exists(_hp):
    _h = open(_hp, encoding="utf-8").read()
    if "assets/annotate.css" not in _h or "assets/annotate.js" not in _h:
        issues.append("ch1-2: 发展史页未引入批注工具栏")
if os.path.exists(_ann_js):
    _r = subprocess.run(["node", "--check", _ann_js], capture_output=True, text=True)
    if _r.returncode != 0:
        issues.append("批注工具栏 JS 语法错误 %s" % _r.stderr.strip()[:160])
    _s = open(_ann_js, encoding="utf-8").read()
    for _need in ("激光笔", "荧光笔", "橡皮擦", "擦除所有墨迹", "放大镜"):
        if _need not in _s:
            issues.append("批注工具栏缺少功能：%s" % _need)
    if "ann-zoomctl" not in _s or "data-zoom-step" not in _s:
        issues.append("批注工具栏缺少页面缩放控件（− 100 +）")
    if "document.documentElement.style.zoom" not in _s or "page-zoom-collapsed" not in _s:
        issues.append("页面缩放未采用整页 zoom 或放大时未收起左侧目录")
    _ann_css_text = open(_ann_css, encoding="utf-8").read()
    if ".ann-zoomctl" not in _ann_css_text or ".ann-zoom-val" not in _ann_css_text:
        issues.append("annotate.css 缺少页面缩放控件样式")

# 标签切换脚本的 KEYS 必须与页面 data-pane 一一对应，否则新增标签会被兜底回「主要内容」
_tabs_js = os.path.join(ROOT, "assets", "tabs.js")
_pane_keys = ("content", "viz", "exercise", "zhenti", "extend", "shixian")
if os.path.exists(_tabs_js):
    _m = re.search(r"var\s+KEYS\s*=\s*\[(.*?)\]", open(_tabs_js, encoding="utf-8").read(), re.S)
    if not _m:
        issues.append("tabs.js 未找到 KEYS 白名单")
    else:
        _keys = re.findall(r"'([^']+)'|\"([^\"]+)\"", _m.group(1))
        _keys = [a or b for a, b in _keys]
        for _k in _pane_keys:
            if _k not in _keys:
                issues.append("tabs.js 的 KEYS 缺少面板 %s（点击会退回主要内容）" % _k)
        for _k in _keys:
            if _k not in _pane_keys:
                issues.append("tabs.js 的 KEYS 含多余键 %s" % _k)
else:
    issues.append("assets/tabs.js 缺失")

# 页头右上角校园背景：图片、清单、样式与轮换脚本
_bg_js = os.path.join(ROOT, "assets", "hero-bg.js")
if not os.path.exists(_bg_js):
    issues.append("assets/hero-bg.js 缺失")
else:
    _r = subprocess.run(["node", "--check", _bg_js], capture_output=True, text=True)
    if _r.returncode != 0:
        issues.append("hero-bg.js JS 语法错误 %s" % _r.stderr.strip()[:160])
_css_path = os.path.join(ROOT, "assets", "common.css")
if os.path.exists(_css_path):
    _css = open(_css_path, encoding="utf-8").read()
    if ".hero-bg" not in _css or not re.search(r"mask-image:\s*linear-gradient", _css):
        issues.append("common.css 缺少 hero-bg 渐隐背景样式")
else:
    issues.append("assets/common.css 缺失")
try:
    sys.path.insert(0, os.path.join(ROOT, ".build"))
    import data_campus
    _campus = data_campus.IMAGES
    if len(_campus) < 40:
        issues.append("校园背景图少于 40 张：%d" % len(_campus))
    for _rel in _campus:
        if not os.path.exists(os.path.join(ROOT, _rel)):
            issues.append("校园背景图缺失 %s" % _rel)
except Exception as _e:
    issues.append("data_campus.py 无法读取：%s" % _e)
for tid in TIDS + ["ch1-2/history"]:
    _p = os.path.join(ROOT, "topics", tid.replace("/", os.sep),
                      "index.html" if "/" not in tid else "history.html")
    if not os.path.exists(_p):
        continue
    _h = open(_p, encoding="utf-8").read()
    if 'id="heroBg"' not in _h:
        issues.append("%s: 缺页头背景层 heroBg" % tid)
    if "window.CAMPUS_IMAGES" not in _h or "assets/hero-bg.js" not in _h:
        issues.append("%s: 未注入校园背景图清单或轮换脚本" % tid)

# 课程主页：由第一章 PPT 整理的招生计划 / 教材 / 参考书
_hp = os.path.join(ROOT, "index.html")
if not os.path.exists(_hp):
    issues.append("课程主页 index.html 缺失")
else:
    _h = open(_hp, encoding="utf-8").read()
    for _need in ("教学计划", "教材", "参考书", "其他参考", "进入课程"):
        if _need not in _h:
            issues.append("课程主页缺少内容：%s" % _need)
    if 'href="topics/ch1-1/index.html"' not in _h:
        issues.append("课程主页缺少进入课程的入口")
    if "http-equiv=\"refresh\"" in _h or "location.replace" in _h:
        issues.append("课程主页仍是跳转页")
    if 'id="heroBg"' not in _h or "assets/home.css" not in _h:
        issues.append("课程主页缺少页头背景或主页样式")
    if '<p class="lead">计算机卓越班2025级 · 2026-2027（二）</p>' not in _h:
        issues.append("课程主页标题下方文字未改为班级学期")
    if "参考书 ★" in _h or "其他参考 ★" in _h or "★" in _h:
        issues.append("课程主页仍残留星号")
    _support = re.search(r'<div class="info-card"><span class="k">课程支持</span>(.*?)</div>', _h, re.S)
    if not _support or 'https://jkleejklee.github.io/OSCourse/' not in _support.group(1) \
            or 'https://github.com/jkleejklee/OSCourse' not in _support.group(1):
        issues.append("课程支持卡片内缺少课程网页与源文件链接")
    if 'class="link-row"' in _h:
        issues.append("课程主页仍保留独立的课程网页/源文件链接行")
    if "CS-Notes" not in _h or "https://cyc2018.xyz/" not in _h \
            or "https://cyc2018.xyz/#/notes/%E8%AE%A1%E7%AE%97%E6%9C%BA%E6%93%8D%E4%BD%9C%E7%B3%BB%E7%BB%9F" not in _h:
        issues.append("课程主页「其他参考」缺少 CS-Notes 主页或操作系统笔记链接")
    for _cover in (
        "cover-textbook-muke.png", "cover-exercise-analysis.jpg",
        "cover-lab-guide.jpg", "cover-os-principle-impl.jpg", "cover-ostep-cn.jpg",
    ):
        if 'media/book/%s' % _cover not in _h:
            issues.append("课程主页缺少封面引用：%s" % _cover)
        if not os.path.exists(os.path.join(ROOT, "media", "book", _cover)):
            issues.append("课程主页封面文件缺失：%s" % _cover)

print("检查知识点数:", len(TIDS))
print("问题数:", len(issues))
for x in issues:
    print("  ✗", x)
if not issues:
    print("  ✓ 全部通过")
