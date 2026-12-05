# -*- coding: utf-8 -*-
"""解析 zhenti/*.md 真题素材，按知识点归类，生成 data_exam.BODIES 的补全内容。
每个知识点页展示 2~4 道最相关真题（原题、年份、分值、考查点、答案、解析）。"""
import os, re, io

BUILD = os.path.dirname(os.path.abspath(__file__))
ZD = os.path.join(BUILD, "zhenti")

# 知识点归类规则: id -> 关键词列表（匹配"考查知识点"标签与题干）
RULES = {
 "ch1-1": ["操作系统概念","并行性","操作系统特征","操作系统功能"],
 "ch1-2": ["操作系统发展","批处理","分时","实时","操作系统分类","系统结构"],
 "ch1-3": ["用户态和内核态","系统调用","中断","陷入","访管","链接","装入","内存映像","访存过程","寄存器类型"],
 "ch1-4": ["系统引导","虚拟机","系统结构","宏内核","微内核"],
 "ch2-1": ["进程状态","进程概念","进程和线程","进程间通信","进程创建","进程内存空间","进程文件管理"],
 "ch2-2": ["处理机调度","调度指标","时间片轮转","高响应比","优先级调整","上下文"],
 "ch2-3": ["同步","互斥","信号量","peterson","管程","条件变量","生产者","读者","哲学家"],
 "ch2-4": ["死锁","银行家"],
 "ch3-1": ["动态分区","页表","分段","段页式","地址变换","地址翻译","内存分配","访存","内存保护","位图"],
 "ch3-2": ["虚拟页式","页面置换","缺页","驻留集","页框分配","内存映射","抖动","工作集","LRU","CLOCK","FIFO"],
 "ch4-1": ["inode","文件物理结构","文件逻辑结构","文件操作","文件保护","文件共享","硬链接","软链接","索引结点"],
 "ch4-2": ["目录","硬链接","软链接","符号链接"],
 "ch4-3": ["外存空间管理","虚拟文件系统","文件系统","空闲","挂载","位示图","成组链接","磁盘空间"],
 "ch5-1": ["中断IO","IO控制","DMA","设备","中断","通道","I/O控制"],
 "ch5-2": ["缓冲区","设备分配","SPOOLing","假脱机","设备独立"],
 "ch5-3": ["磁盘调度","磁盘","固态硬盘","SSD","磁盘结构","磁盘格式化"],
}

# 关键词 -> 中文考点名（用于显示）
def esc(s):
    return (s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"))

def md_inline(s):
    """处理行内 markdown: **加粗** 与 `代码`"""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

def md_to_html(text):
    """把题干/解析 markdown 段落转换为 HTML（支持表格、行内样式）"""
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.startswith("|") and i+1 < len(lines) and re.match(r"^\|[\s\-:|]+\|", lines[i+1]):
            # 表格
            header = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append('<div class="table-wrap"><table><thead><tr>')
            out.append("".join("<th>%s</th>" % md_inline(c) for c in header))
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>" + "".join("<td>%s</td>" % md_inline(c) for c in r) + "</tr>")
            out.append("</tbody></table></div>")
            continue
        if ln.strip()=="":
            i += 1; continue
        out.append("<p>%s</p>" % md_inline(ln))
        i += 1
    return "\n".join(out)

def parse_questions(mdpath):
    """解析单个年份 md，返回题目列表"""
    with io.open(mdpath,"r",encoding="utf-8") as f:
        txt = f.read()
    # 按 "## 第 N 题" 分块
    blocks = re.split(r"\n##\s+第\s*\d+\s*题", txt)
    qs = []
    for b in blocks:
        if "### 题干原文" not in b: continue
        q = {}
        m = re.search(r"\*\*年份\*\*：(\d+)", b); q["year"] = m.group(1) if m else ""
        m = re.search(r"\*\*题号\*\*：(\d+)", b); q["num"] = m.group(1) if m else ""
        m = re.search(r"\*\*题型\*\*：(.+)", b); q["type"] = m.group(1).strip() if m else ""
        m = re.search(r"\*\*分值\*\*：(.+)", b); q["score"] = m.group(1).strip() if m else ""
        m = re.search(r"\*\*考查知识点\*\*：(.+)", b); q["kp"] = m.group(1).strip() if m else ""
        m = re.search(r"### 题干原文\s*\n(.*?)(?=\n### 正确答案)", b, re.S); q["stem"] = m.group(1).strip() if m else ""
        m = re.search(r"### 正确答案\s*\n(.*?)(?=\n### 解析)", b, re.S); q["ans"] = m.group(1).strip() if m else ""
        m = re.search(r"### 解析\s*\n(.*)", b, re.S); q["explain"] = m.group(1).strip() if m else ""
        qs.append(q)
    return qs

def classify(q):
    """返回该真题匹配的知识点 id 列表（按相关性）"""
    hay = (q["kp"] + " " + q["stem"]).lower()
    scores = {}
    for tid, kws in RULES.items():
        sc = 0
        for kw in kws:
            if kw.lower() in hay:
                sc += 3 if kw.lower() in q["kp"].lower() else 1
        if sc>0: scores[tid]=sc
    return scores

def exam_card(q):
    """生成一道真题的 HTML 卡片"""
    # 判断是否为选择题（有 A. 选项）
    opts = re.findall(r"^([A-D])[\.．、]\s*(.+)$", q["stem"], re.M)
    stem_html = md_to_html(q["stem"])
    parts = []
    parts.append('<div class="exam">')
    parts.append('<div class="exam-head">')
    parts.append('<span class="exam-year">%s 统考 · 第 %s 题</span>' % (q["year"], q["num"]))
    if q["score"] and "分" in q["score"]:
        parts.append('<span class="chip sc">%s</span>' % esc(q["score"]))
    parts.append('<span class="chip">%s</span>' % esc(q["type"]))
    if q["kp"]:
        parts.append('<span class="chip pt">考查点：%s</span>' % esc(q["kp"]))
    parts.append('</div>')
    parts.append('<div class="exam-stem">%s</div>' % stem_html)
    # 答案（折叠）
    ans = q["ans"].strip()
    if ans and ans not in ("无","（略）"):
        if re.fullmatch(r"[A-Da-d]", ans):
            ans_html = "<b>正确答案</b>　<span style='font-size:17px;color:#2E6E43;font-weight:800'>%s</span>" % esc(ans.upper())
        else:
            ans_html = "<b>参考答案</b><br>" + md_to_html(ans)
        parts.append('<details class="fold"><summary>参考答案</summary><div class="fold-body"><div class="ans">%s</div></div></details>' % ans_html)
    # 解析（折叠）
    ex = q["explain"].strip()
    if ex and ("未提供" not in ex) and ex != "无":
        parts.append('<details class="fold"><summary>试题解析</summary><div class="fold-body"><div class="explain">%s</div></div></details>' % md_to_html(ex))
    parts.append('</div>')
    return "\n".join(parts)

def main():
    # 读取全部真题
    allq = []
    for fn in sorted(os.listdir(ZD)):
        if fn.endswith(".md"):
            allq.extend(parse_questions(os.path.join(ZD, fn)))
    print("total questions:", len(allq))
    # 归类
    buckets = {tid: [] for tid in RULES}
    for q in allq:
        sc = classify(q)
        for tid, s in sc.items():
            buckets[tid].append((s, q))
    # 生成每个知识点的真题页 BODIES 覆盖片段
    out = ["# -*- coding: utf-8 -*-\n", "BODIES = {}\n"]
    for tid in RULES:
        items = sorted(buckets[tid], key=lambda x: -x[0])
        # 该知识点所有真题，按年份从新到旧排列，全部列出详细内容
        allq = sorted(set((q["year"], q["num"], q["stem"], s) for s,q in items), reverse=True)
        # 用 (year,num) 去重（同一题归入多个知识点时只显示一次）
        seen = set(); qlist = []
        for s, q in sorted(items, key=lambda x: (x[1]["year"], x[1]["num"]), reverse=True):
            key = (q["year"], q["num"])
            if key in seen: continue
            seen.add(key); qlist.append(q)
        body = ['<div class="panel">']
        body.append('<h2 class="sec">真题 · 知识点对应（共 %d 题）</h2>' % len(qlist))
        if qlist:
            for q in qlist:
                body.append(exam_card(q))
        else:
            body.append('<div class="note"><span class="label">说明</span>该知识点以理解为主，历年真题多在其他章节综合题中综合考查。</div>')
        body.append('</div>')
        out.append('BODIES["%s"] = r"""%s"""\n' % (tid, "\n".join(body)))
    with io.open(os.path.join(BUILD,"data_exam_auto.py"),"w",encoding="utf-8") as f:
        f.write("\n".join(out))
    for tid in RULES:
        print(tid, "->", len(buckets[tid]), "题")

if __name__ == "__main__":
    main()
