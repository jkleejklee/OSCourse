# -*- coding: utf-8 -*-
"""校验 data_refs.py 里的每条参考资料是否可访问（跟随重定向，超时 15s）。"""
import sys, io, os, ssl, urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_refs import REFS

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")


def head(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return url, r.status, len(r.read(2048))
    except Exception as e:
        return url, getattr(e, "code", "ERR"), str(e)[:60]


def main():
    urls = []
    for tid, items in REFS.items():
        for t, u, d in items:
            urls.append(u)
    uniq = sorted(set(urls))
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(head, uniq))
    bad = [(u, c, m) for u, c, m in res if c != 200]
    print("知识点: %d  条目: %d  去重后: %d" % (len(REFS), len(urls), len(uniq)))
    for u, c, m in bad:
        print("  [%s] %s  %s" % (c, u, m))
    print("异常链接: %d" % len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
