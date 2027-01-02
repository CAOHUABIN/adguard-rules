# AdGuard 拦截规则合集（每日自动更新）

多源合并去重生成的 AdGuard 拦截规则与 DNS 拦截清单，每日自动重新拉取来源、合并去重并推送更新。

- 全格式广告过滤规则（本地生成，不经 CDN 分发）：**589898** 条（adguard_rules_merged.txt）
- DNS 拦截域名：**633747** 个（dns_blocklist*.txt）
- 国内网络专用规则：**126799** 条 / **108181** 个域名（adguard_cn_rules.txt 等）
- **国内外统一 DNS 订阅：636637** 个域名（dns_unified_adguard.txt，已合并去重并应用白名单）
- 白名单放行域名：**0** 个（whitelist_adguard.txt）

## 订阅地址（AdGuard / AdGuard Home 直接添加）

> 以下均为 **jsDelivr CDN 加速地址，国内可直接访问**（GitHub raw 在国内常无法访问，仅作海外备用）。

### 推荐：只加这一条（国内外合一）

国际 + 国内 DNS 来源合并去重，并已剔除白名单域名。AdGuard Home 只需添加这一条即可覆盖国内外广告与跟踪。

**国内外统一 DNS 拦截（AdGuard `||域名^` 格式）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_unified_adguard.txt

**白名单放行规则（`@@` 例外，可选）**

把误杀的域名写入仓库根目录 `whitelist.txt`（每行一个，默认含子域），每日更新后自动生成；也可作为 AGH 允许列表单独订阅，对所有拦截列表全局生效。

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/whitelist_adguard.txt

**国际 DNS 拦截（AdGuard `||域名^` 格式）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_blocklist_adguard.txt

**Safari 精简拦截规则（主机名版，约 4.9 万条）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/safari_rules.txt


> **注意**：全格式规则 `adguard_rules_merged.txt` 与国际 DNS 的纯域名/hosts 格式体积过大，已移出 CDN 仓库以保证单包在 jsDelivr 50MB 上限内；CDN 仅分发上方 AdGuard `||域名^` 格式与 Safari 精简版，拦截域名集合与纯域名/hosts 格式完全相同。

海外/备用（GitHub raw）：`https://raw.githubusercontent.com/CAOHUABIN/adguard-rules/main/<文件名>`

## 国内网络专用规则（轻量，聚焦国内站点）

由 AdGuard Chinese filter + EasyList China + 乘风(CJX) + anti-AD + jiekouAD + AWAvenue Ads Rule 合并去重生成，专为国内网络环境整理，不含国际全量列表，体积更小、误伤更低。

**国内 DNS 拦截（AdGuard `||域名^` 格式，推荐）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_cn_blocklist_adguard.txt

**国内 DNS 拦截（一行一个域名）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_cn_blocklist.txt

**国内 DNS 拦截（hosts 格式）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/dns_cn_blocklist_hosts.txt

**国内全格式广告过滤规则**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/adguard_cn_rules.txt

**国内 Safari 精简（iPhone/iPad AdGuard，约 4.9 万条）**

https://cdn.jsdelivr.net/gh/CAOHUABIN/adguard-rules@main/safari_cn_rules.txt


> 需要同时拦截国际站点广告时，建议叠加全量规则或国际通用列表。

## 合并来源

- **[广告] AdGuard Base filter（基础广告过滤）**（146537 条）
  https://filters.adtidy.org/extension/ublock/filters/2.txt
- **[隐私] AdGuard Tracking Protection（跟踪防护）**（183995 条）
  https://filters.adtidy.org/extension/ublock/filters/3.txt
- **[社交] AdGuard Social Media（社交媒体）**（16778 条）
  https://filters.adtidy.org/extension/ublock/filters/4.txt
- **[广告] AdGuard Mobile Ads（移动端广告）**（8113 条）
  https://filters.adtidy.org/extension/ublock/filters/11.txt
- **[干扰] AdGuard Annoyances（干扰元素）**（61278 条）
  https://filters.adtidy.org/extension/ublock/filters/14.txt
- **[广告] AdGuard DNS filter（DNS广告过滤）**（213861 条）
  https://filters.adtidy.org/extension/ublock/filters/15.txt
- **[隐私] AdGuard URL Tracking（URL跟踪参数清除）**（2775 条）
  https://filters.adtidy.org/extension/ublock/filters/17.txt
- **[中文] AdGuard Chinese filter（中文过滤）**（20738 条）
  https://filters.adtidy.org/extension/ublock/filters/224.txt
- **[广告] EasyList（国际广告）**（88267 条）
  https://easylist-downloads.adblockplus.org/easylist.txt
- **[隐私] EasyPrivacy（国际隐私/跟踪）**（54162 条）
  https://easylist-downloads.adblockplus.org/easyprivacy.txt
- **[中文] EasyList China（中文广告）**（17633 条）
  https://raw.githubusercontent.com/easylist/easylistchina/master/easylistchina.txt
- **[中文] 乘风广告过滤规则（CJX）**（1174 条）
  https://raw.githubusercontent.com/xinggsf/Adblock-Plus-Rule/master/rule.txt
- **[广告] AdGuard DNS filter（iOS 专用版）**（213882 条）
  https://filters.adtidy.org/dns/filter_1_ios.txt
- **[广告] 217heidai AdBlock DNS（合并去重 DNS）**（241907 条）
  https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblockdns.txt
- **[中文] 217heidai AdBlock DNS Lite（国内 DNS）**（8496 条）
  https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblockdnslite.txt
- **[广告] 217heidai AdBlock Filter（全格式合并）**（102777 条）
  https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblockfilters.txt
- **[中文] 217heidai AdBlock Filter Lite（国内全格式）**（43044 条）
  https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblockfilterslite.txt

## 说明

- 本仓库每日自动更新（重新拉取各来源 → 合并去重 → 白名单过滤 → 推送）。
- 全格式文件较大（数十万条），低配置设备建议用 DNS 域名版。
- 白名单：编辑 `whitelist.txt`，每行一个域名（`example.com` 同时放行其子域）；统一订阅会剔除命中域名，并生成 `whitelist_adguard.txt` 作为全局 `@@` 例外。
- 版本号采用定长格式 `YYYY.MM.DD.HHMM`（北京时间），便于排序与比对。
- 生成脚本见 tools/ 目录，可自行复现。

