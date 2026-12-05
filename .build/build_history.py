# -*- coding: utf-8 -*-
"""按年代自动收集维基百科计算史图片，生成 ch1-2 时间轴用的图片数据。

数据源：src/维基百科_计算史图片（图片 + 图片清单.csv）。
产出：
  media/history/<stage>/NNN_<year>.<ext>   站点内图片副本（离线可用）
  data_history.py                           STAGES 数据（每阶段含全部年代匹配图片）

选择策略：文件名或说明中出现的年份落在阶段年代区间内即收录；按内容哈希去重，
按该区间内最早年份升序排列；同一张图只归入最先匹配的阶段。
"""
import os, io, re, csv, hashlib, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src", "维基百科_计算史图片")
OUT_IMG = os.path.join(ROOT, "assets", "history")
OUT_PY = os.path.join(DATA, "data_history.py")

STAGES = [
    dict(id="manual", name="手工操作", era="1940 年代", lo=1940, hi=1949,
         context=[
             "1940 年代没有真正意义上的操作系统。程序员把指令和数据做成穿孔卡片，亲自上机装卸、排队、等待，一台机器一次只服务一个人。",
             "这一组图片记录了当时的计算设备与人工操作场景：计算资源极其昂贵，而人的操作速度远远跟不上电子线路的速度，CPU 大量时间耗在等待人工干预上。",
             "由此产生第一个核心矛盾——人机矛盾。解决思路是把一批作业预先集中起来，由机器自动依次执行，这就是下一阶段的批处理。",
         ]),
    dict(id="single-batch", name="单道批处理", era="1950 年代", lo=1950, hi=1959,
         context=[
             "1950 年代出现单道批处理系统：操作员把许多用户的作业收集成一批，先用脱机方式录入磁带或卡片，再由监督程序自动逐个调入内存运行。",
             "图中大量打孔卡片与早期机器说明当时作业的载体与规模——数据以物理卡片的形式被搬运、排序和保管，机器则尽量不再等待人。",
             "单道批处理减少了人工干预，但内存中始终只有一道作业。它一旦等待 I/O，CPU 就只能空闲，资源利用率仍然很低。",
         ]),
    dict(id="multi-batch", name="多道批处理", era="1960 年代", lo=1960, hi=1969,
         context=[
             "1960 年代，多道程序设计走向成熟。内存里同时放入多道作业，当一道作业等待 I/O 时，监督程序立即把 CPU 切给另一道作业。",
             "这一时期的图片以大型机、早期存储与终端为主：硬件体积庞大、价格高昂，因此“让 CPU 尽量不空闲”成为操作系统设计的第一目标。",
             "多道批处理带来吞吐量与资源利用率的跃升，也让操作系统第一次真正具备“并发”能力；代价是用户无法与正在运行的作业交互。",
         ]),
    dict(id="time-sharing", name="分时系统", era="1960 年代 · 交互转向", lo=1960, hi=1969,
         context=[
             "同一时期，人们不满足于“提交作业后等待打印结果”，于是产生了分时系统：把 CPU 时间切成很短的时间片，多个终端用户轮流使用主机。",
             "图中连接到中央计算机的终端、早期图形界面与视频会议系统，正是分时系统的典型形态。每个用户都感觉自己独占机器，而实际上大家共享同一台昂贵主机。",
             "分时系统带来多路性、独立性、及时性与交互性，人机关系从“提交—等待”变成“对话”，也为后来的交互式操作系统奠定了基础。",
         ]),
    dict(id="real-time", name="实时系统", era="1970 年代", lo=1970, hi=1979,
         context=[
             "1970 年代，小型机与微处理器迅速普及，计算能力开始进入工业控制、航空航天等现场环境，实时系统由此受到重视。",
             "这一组图片里的 Unix 分时系统、早期个人计算机与图形界面原型，体现了这一时期软件思想的成熟与硬件的小型化。",
             "实时系统追求的不是平均速度快，而是在严格时限内完成响应：硬实时超时即算失败，因此可靠性与可预测性比分时系统的“交互流畅”更关键。",
         ]),
    dict(id="network", name="网络 / 分布式", era="1980 年代以后", lo=1980, hi=2026,
         context=[
             "1980 年代以后，计算机从孤岛走向互联。网络操作系统解决资源共享与通信，分布式操作系统进一步把多台机器统一管理，对用户呈现为一台计算机。",
             "下面按年代列出个人计算机、笔记本、万维网、超级计算与量子计算等图片：从单机性能走向互联与协同，正是这一阶段操作系统演进的硬件背景。",
             "这一阶段的关键词从“单机利用率”转向“多机协同”：透明性、容错性、安全性与通信开销成为新的设计约束，也延续到今天的云计算与数据中心操作系统。",
         ]),
]


def load_catalog():
    """中文说明 / 来源页面 / 许可，按站点内相对路径索引。"""
    out = {}
    with io.open(os.path.join(SRC, "图片清单.csv"), encoding="utf-8-sig", newline="") as f:
        for row in csv.reader(f):
            if len(row) < 5 or not row[0].strip():
                continue
            key = row[0].strip().replace("/", os.sep)
            desc = re.sub(r"\[\s*\d+\s*\]", "", row[1]).strip()
            out[key] = dict(desc=desc, page=row[3].strip(), license=row[4].strip())
    return out


def collect():
    catalog = load_catalog()
    items = []
    for dp, dn, fn in os.walk(SRC):
        for name in fn:
            if not name.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp")):
                continue
            full = os.path.join(dp, name)
            rel = os.path.relpath(full, SRC)
            size = os.path.getsize(full)
            if size < 10000:
                continue
            info = catalog.get(rel, {})
            text = rel + " " + info.get("desc", "")
            years = sorted(set(int(y) for y in re.findall(
                r"(?<!\d)((?:1[5-9]|20)\d{2})(?!\d)", text)))
            with open(full, "rb") as f:
                digest = hashlib.md5(f.read()).hexdigest()
            items.append(dict(full=full, rel=rel, text=text.lower(), years=years,
                              desc=info.get("desc", "") or os.path.splitext(name)[0],
                              page=info.get("page", ""), license=info.get("license", ""),
                              size=size, digest=digest))
    return items


def main():
    items = collect()
    if os.path.isdir(OUT_IMG):
        shutil.rmtree(OUT_IMG)
    os.makedirs(OUT_IMG)

    result = []
    for st in STAGES:
        # 阶段之间允许重叠（如 1960 年代多道批处理与分时系统），只在本阶段去重
        seen = set()
        cands = [it for it in items
                 if it["digest"] not in seen
                 and any(st["lo"] <= y <= st["hi"] for y in it["years"])]
        cands.sort(key=lambda it: (min(y for y in it["years"] if st["lo"] <= y <= st["hi"]),
                                   it["rel"]))
        stage_dir = os.path.join(OUT_IMG, st["id"])
        os.makedirs(stage_dir)
        gallery = []
        for n, it in enumerate(cands, 1):
            seen.add(it["digest"])
            year = min(y for y in it["years"] if st["lo"] <= y <= st["hi"])
            ext = os.path.splitext(it["rel"])[1].lower()
            fname = "%03d_%d%s" % (n, year, ext)
            shutil.copyfile(it["full"], os.path.join(stage_dir, fname))
            gallery.append(dict(year=year, decade=(year // 10) * 10,
                                image="media/history/%s/%s" % (st["id"], fname),
                                source=it["rel"], caption=it["desc"],
                                page=it["page"], license=it["license"]))
        result.append(dict(st, images=gallery))
        print("%-12s %3d 张  %d-%d" % (st["id"], len(gallery), st["lo"], st["hi"]))

    def pystr(v):
        return '"' + str(v).replace("\\", "\\\\").replace('"', '\\"') + '"'

    lines = ['# -*- coding: utf-8 -*-',
             '"""由 build_history.py 自动生成：6 个发展阶段、按年代排列的计算史图片。"""',
             'STAGES = [']
    for r in result:
        lines.append('  dict(id=%s, name=%s, era=%s, images=[' %
                     (pystr(r["id"]), pystr(r["name"]), pystr(r["era"])))
        for im in r["images"]:
            lines.append('    dict(year=%d, decade=%d, image=%s, source=%s,' %
                         (im["year"], im["decade"], pystr(im["image"]), pystr(im["source"])))
            lines.append('         caption=%s, page=%s, license=%s),' %
                         (pystr(im["caption"]), pystr(im["page"]), pystr(im["license"])))
        lines.append('  ], context=[')
        for c in r["context"]:
            lines.append('      %s,' % pystr(c))
        lines.append('  ]),')
    lines.append(']')
    lines.append('')
    io.open(OUT_PY, "w", encoding="utf-8").write("\n".join(lines))
    total = sum(len(r["images"]) for r in result)
    print("wrote", OUT_PY, "with", total, "images")


if __name__ == "__main__":
    main()
