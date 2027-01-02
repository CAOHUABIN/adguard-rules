#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从生成的规则文件头部读取统计信息，重新生成完整 README（覆盖写入，避免重复追加）。"""
import os, re

OUT = os.path.join(os.environ.get("ADGUARD_ROOT") or os.path.dirname(os.path.abspath(__file__)), "output")

def header_kv(path, key):
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("!") or line.startswith("#"):
                    if key in line:
                        m = re.search(r":\s*([\d,]+)", line)
                        if m:
                            return m.group(1)
    except Exception:
        pass
    return "?"

def main():
    # 读取合并规则文件的来源清单与总数
    sources = []
    total_rules = "?"
    with open(os.path.join(OUT, "adguard_rules_merged.txt"), "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("! 合并去重后唯一规则总数"):
                m = re.search(r":\s*([\d]+)", line)
                if m:
                    total_rules = m.group(1)
            m = re.match(r"!\s+\[([^\]]+)\]\s+(.+?)\s+\((\d+)\s+条\):\s*(\S+)", line.strip())
            if m:
                sources.append((m.group(1), m.group(2), m.group(3), m.group(4)))

    # 读取 DNS 域名数
    dns_count = "?"
    with open(os.path.join(OUT, "dns_blocklist.txt"), "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("# 唯一域名数"):
                m = re.search(r":\s*([\d]+)", line)
                if m:
                    dns_count = m.group(1)

    # 读取国内网络专用规则统计（若存在）
    cn_rules = cn_dns = None
    cn_path_rules = os.path.join(OUT, "adguard_cn_rules.txt")
    cn_path_dns = os.path.join(OUT, "dns_cn_blocklist.txt")
    if os.path.exists(cn_path_rules):
        for line in open(cn_path_rules, encoding="utf-8"):
            if line.startswith("! 合并去重后唯一规则总数"):
                m = re.search(r":\s*([\d]+)", line)
                if m:
                    cn_rules = m.group(1)
                    break
    if os.path.exists(cn_path_dns):
        for line in open(cn_path_dns, encoding="utf-8"):
            if line.startswith("# 唯一域名数"):
                m = re.search(r":\s*([\d]+)", line)
                if m:
                    cn_dns = m.group(1)
                    break

    # 读取统一订阅与白名单统计
    unified_count = wl_count = None
    unified_path = os.path.join(OUT, "dns_unified_adguard.txt")
    wl_path = os.path.join(OUT, "whitelist_adguard.txt")
    if os.path.exists(unified_path):
        for line in open(unified_path, encoding="utf-8"):
            if line.startswith("! 唯一域名数"):
                m = re.search(r":\s*([\d,]+)", line)
                if m:
                    unified_count = m.group(1)
                    break
    if os.path.exists(wl_path):
        for line in open(wl_path, encoding="utf-8"):
            if line.startswith("! 放行域名数"):
                m = re.search(r":\s*([\d,]+)", line)
                if m:
                    wl_count = m.group(1)
                    break

    L = []
    L.append("# AdGuard 拦截规则合集（每日自动更新）")
    L.append("")
    L.append("多源合并去重生成的 AdGuard 拦截规则与 DNS 拦截清单，每日自动重新拉取来源、合并去重并推送更新。")
    L.append("")
    L.append(f"- 全格式广告过滤规则（本地生成，不经 CDN 分发）：**{total_rules}** 条（adguard_rules_merged.txt）")
    L.append(f"- DNS 拦截域名：**{dns_count}** 个（dns_blocklist*.txt）")
    if cn_rules is not None:
        L.append(f"- 国内网络专用规则：**{cn_rules}** 条 / **{cn_dns}** 个域名（adguard_cn_rules.txt 等）")
    if unified_count is not None:
        L.append(f"- **国内外统一 DNS 订阅：{unified_count}** 个域名（dns_unified_adguard.txt，已合并去重并应用白名单）")
    if wl_count is not None:
        L.append(f"- 白名单放行域名：**{wl_count}** 个（whitelist_adguard.txt）")
    L.append("")
    L.append("## 订阅地址（AdGuard / AdGuard Home 直接添加）")
    L.append("")
    L.append("> 以下均为 **jsDelivr CDN 加速地址，国内可直接访问**（GitHub raw 在国内常无法访问，仅作海外备用）。")
    L.append("")
    if unified_count is not None:
        L.append("### 推荐：只加这一条（国内外合一）")
        L.append("")
        L.append("国际 + 国内 DNS 来源合并去重，并已剔除白名单域名。AdGuard Home 只需添加这一条即可覆盖国内外广告与跟踪。")
        L.append("")
        L.append("**国内外统一 DNS 拦截（AdGuard `||域名^` 格式）**")
        L.append("")
        L.append("https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_unified_adguard.txt")
        L.append("")
        L.append("**白名单放行规则（`@@` 例外，可选）**")
        L.append("")
        L.append("把误杀的域名写入仓库根目录 `whitelist.txt`（每行一个，默认含子域），每日更新后自动生成；也可作为 AGH 允许列表单独订阅，对所有拦截列表全局生效。")
        L.append("")
        L.append("https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/whitelist_adguard.txt")
        L.append("")
    subs = [
        ("国际 DNS 拦截（AdGuard `||域名^` 格式）", "dns_blocklist_adguard.txt"),
        ("Safari 精简拦截规则（主机名版，约 4.9 万条）", "safari_rules.txt"),
    ]
    for label, fn in subs:
        L.append(f"**{label}**")
        L.append("")
        L.append(f"https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/{fn}")
        L.append("")
    L.append("")
    L.append("> **注意**：全格式规则 `adguard_rules_merged.txt` 与国际 DNS 的纯域名/hosts 格式体积过大，已移出 CDN 仓库以保证单包在 jsDelivr 50MB 上限内；CDN 仅分发上方 AdGuard `||域名^` 格式与 Safari 精简版，拦截域名集合与纯域名/hosts 格式完全相同。")
    L.append("")
    L.append("海外/备用（GitHub raw）：`https://raw.githubusercontent.com/CAOHUABIN/adguard-rules/main/<文件名>`")
    L.append("")
    L.append("## 国内网络专用规则（轻量，聚焦国内站点）")
    L.append("")
    L.append("由 AdGuard Chinese filter + EasyList China + 乘风(CJX) + anti-AD + jiekouAD + AWAvenue Ads Rule 合并去重生成，专为国内网络环境整理，不含国际全量列表，体积更小、误伤更低。")
    L.append("")
    cn_subs = [
        ("国内 DNS 拦截（AdGuard `||域名^` 格式，推荐）", "dns_cn_blocklist_adguard.txt"),
        ("国内 DNS 拦截（一行一个域名）", "dns_cn_blocklist.txt"),
        ("国内 DNS 拦截（hosts 格式）", "dns_cn_blocklist_hosts.txt"),
        ("国内全格式广告过滤规则", "adguard_cn_rules.txt"),
        ("国内 Safari 精简（iPhone/iPad AdGuard，约 4.9 万条）", "safari_cn_rules.txt"),
    ]
    for label, fn in cn_subs:
        L.append(f"**{label}**")
        L.append("")
        L.append(f"https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/{fn}")
        L.append("")
    L.append("")
    L.append("> 需要同时拦截国际站点广告时，建议叠加全量规则或国际通用列表。")
    L.append("")
    L.append("## 合并来源")
    L.append("")
    for cat, name, cnt, url in sources:
        L.append(f"- **[{cat}] {name}**（{cnt} 条）")
        L.append(f"  {url}")
    L.append("")
    L.append("## 说明")
    L.append("")
    L.append("- 本仓库每日自动更新（重新拉取各来源 → 合并去重 → 白名单过滤 → 推送）。")
    L.append("- 全格式文件较大（数十万条），低配置设备建议用 DNS 域名版。")
    L.append("- 白名单：编辑 `whitelist.txt`，每行一个域名（`example.com` 同时放行其子域）；统一订阅会剔除命中域名，并生成 `whitelist_adguard.txt` 作为全局 `@@` 例外。")
    L.append("- 版本号采用定长格式 `YYYY.MM.DD.HHMM`（北京时间），便于排序与比对。")
    L.append("- 生成脚本见 tools/ 目录，可自行复现。")
    L.append("")
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"[写出] README.md（规则 {total_rules}，DNS {dns_count}，来源 {len(sources)}）")

if __name__ == "__main__":
    main()
