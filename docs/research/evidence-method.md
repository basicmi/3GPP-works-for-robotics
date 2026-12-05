# Evidence Matrix 使用规范（V0.2）

## 证据与研究点
机器可读索引位于 docs/data/。Evidence Explorer 与研究点采用稳定 ID 关联；一个研究点可映射多条证据。同一来源的存在不代表所有关联研究假设均被证实。

| verification | 含义 |
|---|---|
| verified | 固定版本、具体条款及记录的事实已核对 |
| metadata_verified | 仅官方登记、责任组或公开专利书目信息已核对 |
| pending | 线索未进行原始文件或权利要求核验 |

status 单独表示 normative、study 或 lead；pending 记录绝不可当成已验证规范结论。所有候选研究点处于 hypothesis。后续增加 proposal/agreement 前必须具备原始会议文档、版本和具体段落。不得将 FL summary 中的公司候选当作最终 agreement。

## 首批已核对
- [TS 38.321 V18.8.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/18.08.00_60/ts_138321v180800p.pdf)：5.4.9 和 6.1.3.72。DSR 的剩余时间来自 LCG 中缓冲 PDCP SDU 的 discard timer；MAC CE 报告剩余时间和缓冲量。该证据不能证明事务级 HARQ expiry 已存在或不存在。
- [TR 38.760-1](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=4448)：官方登记为 Rel-20 draft、RAN1 负责。
- [TR 38.760-2](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=4474)：官方登记为 Rel-20 draft、RAN2 负责。

核验日期 2026-12-05。两个 TR 仅核对登记信息，没有确认最新技术正文或 agreements。

## V0.2.5 阅读记录
[Source review](source-review.md) 区分官方 CR 登记、第三方 TDoc 索引、部分公开权利要求阅读与未核查线索。第三方索引不能提升 6G 原文核验等级。

## 工作流
1. 从原始 TDoc archive 获取公开可访问版本，记录 meeting、agenda、版本、来源。
2. 区分 company contribution、FL summary、meeting agreement、TR draft 与 TS。
3. 对每个事实单独记录定位、核验日期及适用条件。
4. 将 evidence ID 与 research ID、experiment ID 关联，保留反例及不确定性。
5. 专利必须确认公开号、优先权、同族和独立权利要求，公开前进行 IP 审查。

## 研究优先级
P0 为本项目优先课题，而非 3GPP 优先级。不得把已核验证据条数解释为技术成熟度或专利新颖性。
