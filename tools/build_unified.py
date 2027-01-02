#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建“国内外统一 DNS 订阅”与“白名单放行订阅”。

输入（output/，由 integrate_dns.py / merge_dedup_cn.py 生成）：
  - dns_blocklist_adguard.txt      国际 DNS（||domain^）
  - dns_cn_blocklist_adguard.txt   国内 DNS（||domain^）
  - whitelist.txt                  放行域名（每行一个，# 注释）

输出：
  - dns_unified_adguard.txt        国际+国内合并去重、剔除白名单后的单一订阅
  - whitelist_adguard.txt          @@||domain^ 例外规则（AGH 允许列表订阅）

白名单匹配：example.com 同时放行 example.com 与 *.example.com（后缀匹配）。
"""
import os
import re

ROOT = os.environ.get("ADGUARD_ROOT") or os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "output")
WHITELIST = os.path.join(ROOT, "whitelist.txt")

ADP_DOMAIN = re.compile(r"^\|\|([a-z0-9][a-z0-9\-]*(\.[a-z0-9][a-z0-9\-]*)+)\^?(?:\$.*)?$")
VALID_DOMAIN = re.compile(r"^[a-z0-9]([a-z0-9\-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9\-]*)+){1,}$")


def clean(dom):
    d = dom.strip().strip(".").lower()
    if ":" in d:  # 去端口
        d = d.split(":")[0].strip(".")
    return d


def load_whitelist():
    """读取白名单，返回后缀域名集合（含子域匹配）。"""
    suffixes = set()
    if not os.path.exists(WHITELIST):
        print(f"[提示] 未找到白名单文件: {WHITELIST}")
        return suffixes
    with open(WHITELIST, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            # 兼容用户直接写 @@||domain^ 或 ||domain^ 的情况
            m = re.match(r"^(?:@@)?\|\|?([a-z0-9.\-]+)\^?", line.lower())
            d = clean(m.group(1)) if m else clean(line)
            if d and VALID_DOMAIN.match(d):
                suffixes.add(d)
            else:
                print(f"[警告] 白名单行无法识别，已跳过: {raw.rstrip()}")
    return suffixes


def is_allowed(domain, suffixes):
    if domain in suffixes:
        return True
    return any(domain.endswith("." + s) for s in suffixes)


def read_adguard_domains(path):
    """从 ||domain^ 格式文件提取去重前的域名列表（保持出现顺序）。"""
    doms = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("!") or s.startswith("#") or s.startswith("[Adblock"):
                continue
            m = ADP_DOMAIN.match(s)
            if m:
                doms.append(clean(m.group(1)))
    return doms


def dedup_keep_order(doms):
    seen = set()
    out = []
    for d in doms:
        if d not in seen:
            seen.add(d)
            out.append(d)
    return out


def write_unified(domains, wl_count, hit_count):
    path = os.path.join(OUT, "dns_unified_adguard.txt")
    header = [
        "[Adblock Plus 2.0]",
        "! Title: 国内外统一 DNS 拦截清单（AdGuard 格式）",
        "! Description: 国际与国内 DNS 来源合并去重，并已剔除白名单域名；单条订阅即可覆盖国内外广告与跟踪，适用于 AdGuard Home。",
        f"! 唯一域名数: {len(domains)}",
        f"! 白名单放行域名数: {wl_count}",
        f"! 白名单实际命中并剔除: {hit_count}",
        "!",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(header) + "\n")
        f.write("\n".join(f"||{d}^" for d in domains) + "\n")
    print(f"[写出] {path}（{len(domains)} 个域名）")


def write_whitelist(suffixes):
    path = os.path.join(OUT, "whitelist_adguard.txt")
    header = [
        "[Adblock Plus 2.0]",
        "! Title: 白名单放行规则（@@ 例外）",
        "! Description: 由 whitelist.txt 生成，放行指定域名及其所有子域；可作为 AdGuard Home 允许列表订阅，对全部拦截列表全局生效。",
        f"! 放行域名数: {len(suffixes)}",
        "!",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(header) + "\n")
        f.write("\n".join(f"@@||{d}^" for d in sorted(suffixes)) + "\n")
    print(f"[写出] {path}（{len(suffixes)} 条放行规则）")


def main():
    suffixes = load_whitelist()
    print(f"[白名单] 载入放行域名 {len(suffixes)} 个")

    merged = set()
    stats = []
    for fname, label in (
        ("dns_blocklist_adguard.txt", "国际 DNS"),
        ("dns_cn_blocklist_adguard.txt", "国内 DNS"),
    ):
        path = os.path.join(OUT, fname)
        if not os.path.exists(path):
            print(f"[跳过] 缺失: {fname}")
            continue
        doms = dedup_keep_order(read_adguard_domains(path))
        stats.append((label, len(doms)))
        merged.update(doms)
        print(f"[读取] {label}: {len(doms)} 个域名")

    total_before = len(merged)
    hit = sum(1 for d in merged if is_allowed(d, suffixes))
    kept = sorted(d for d in merged if not is_allowed(d, suffixes))

    print(f"[合并] 国际+国内去重后 {total_before} 个；白名单命中剔除 {hit} 个；最终 {len(kept)} 个")

    write_unified(kept, len(suffixes), hit)
    write_whitelist(suffixes)


if __name__ == "__main__":
    main()
