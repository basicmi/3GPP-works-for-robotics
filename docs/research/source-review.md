# Source review 与仿真基线门槛（V0.2.5）

核验日期：2026-12-05。本轮阅读五件公开专利的部分权利要求、四份 RAN1 第三方索引以及一条官方 NR CR 登记。原始 6G ZIP 未能打开，未确认任何 6G agreement。专利文本来自 Google Patents，未核验全部权利要求、完整同族或官方法律状态。公开仓库仅记录已公开信息和研究边界。

## 已读取的专利
| 公开号 | 优先权日期（索引所列） | 公开日 | 阅读范围 |
|---|---|---|---|
| [WO2025227545A1](https://patents.google.com/patent/WO2025227545A1/en) | 2024-05-03 | 2025-11-06 | 1、3、10–12 |
| [CN120787461A](https://patents.google.com/patent/CN120787461A/en) | 2022-12-20 | 2025-10-14 | 1 |
| [WO2023245481A1](https://patents.google.com/patent/WO2023245481A1/en) | 2022-06-22 | 2023-12-28 | 1–7 |
| [US11552746B2](https://patents.google.com/patent/US11552746B2/en) | 2019-06-27 | 2023-01-10 | 1–4 |
| [US20230217304A1](https://patents.google.com/patent/US20230217304A1/en) | 2020-06-19 | 2023-07-06 | 119、121–122 |

### WO2025227545A1
Central node configures distributed inference across multiple UEs using capability information; dependent claims include inference time and scheduling.

研究边界：C1/C3/C5: multi-UE distributed inference differs from a robot uploading observations to an edge server and receiving a variable-time response. Check remaining claims and family before assessing overlap.

### CN120787461A
Application indication and joint scheduling configuration; UE estimates future UL buffer from received DL traffic volume.

研究边界：C1: claim 1 concerns DL-to-UL dependence, not the same direction as UL-compute-DL. Search reverse-direction and variable completion cases; no conclusion about other claims.

### WO2023245481A1
UL retransmission termination after logical-channel delay budget expiry, including skipping scheduled transmission; dependent claims address DRX/CG timers and minimum budget for mixed channels.

研究边界：B2: generic deadline-based HARQ stopping and mixed-channel budget handling are already disclosed. Compare transaction-level validity and bilateral context synchronization, without assuming novelty.

### US11552746B2
Receiver monitors an initial transmission on one entity and, following negative acknowledgement, monitors retransmission on a different entity.

研究边界：A2: reviewed claim is a network-to-UE receive procedure. Do not equate it to all UL cross-carrier HARQ; review other independent claims, related family and SCMC constraints.

### US20230217304A1
Terminal predicts buffer size and confidence over a time interval; requests/reports predicted size and sends BSR subject to probability threshold.

研究边界：B1/C3: prediction and confidence thresholds are established prior-art leads. Compare computation-ready time and release behavior; inspect granted US12501311B2 separately.

## TDoc 核查
- [R1-2601573](https://www.wirelessdiff.com/RAN1/124/tdoc/R1-2601573/)：RAN1#124，10.5.0，第三方索引所列 noted。Third-party index describes bandwidth alternatives and dynamic TDD discussion; not proof of adopted SCMC.
- [R1-2600298](https://www.wirelessdiff.com/RAN1/124/tdoc/R1-2600298/)：RAN1#124，10.5.0，第三方索引所列 not treated。Index describes native duplex symbol and SCMC proposals, including a TB over fragmented spectrum; not agreement.
- [R1-2603348](https://www.wirelessdiff.com/RAN1/124bis/tdoc/R1-2603348/)：RAN1#124bis，10.5.4.1，第三方索引所列 noted。Index describes modular DCI, joint scheduling and monitoring adaptation study options. No proof of variable compute response semantics.
- [R1-2601938](https://www.wirelessdiff.com/RAN1/124bis/tdoc/R1-2601938/)：RAN1#124bis，10.5.5，第三方索引所列 not treated。Index describes predicted traffic SR and CLI proposals; original wording and disposition still need review.
第三方摘要可能有错误，不改变 TDoc 在证据库的 pending 状态。尚未核查 RAN1#127、RAN2 原文及会议 conclusions。

## Rel-19 LP-WUS
[官方 CR 列表](https://portal.3gpp.org/ChangeRequests.aspx?q=1&release=194&versionId=98970) 显示 TS 38.211 CR 0182 rev1、R1-2603460、RP-261342 分别在 RAN1#124bis agreed、RAN#112 approved，关联 NR_LPWUS-Core。只验证登记事实，未核查 CR 正文。C2 必须使用现有 LP-WUS/DRX 为强基线，不能把唤醒信号本身当作 6G 创新。

## V0.3 仿真基线门槛
| 实验 | 首轮可运行的抽象基线 | 公平性约束 | 待核查 |
|---|---|---|---|
| E09 | 独立动态调度、预测辅助动态调度、固定 offset、软响应窗口 | 相同业务/算力/无线资源、预测误差、控制机会；软窗口不提前占用 PDSCH | 6G joint UL/DL 的真实配置、DCI 与调度时序 |
| E10 | 持续监测 sanity check、可调 DRX、抽象 WUS + fallback、计算感知唤醒 | 相同接收可靠性目标、误检/漏检、启动时延、其他业务、监测功耗 | Rel-19 LP-WUS 具体配置与时序、6G 研究进度 |

首轮为事件级抽象模型，不宣称 NR/6G 合规。采用共同随机输入，记录预测信息、开销与所有假设；实际 Release 特性对标需等待原文条款与配置参数。先实现基线和反例，再判断新信令必要性。

## 维护
source-reviews.json 保存补充阅读范围；evidence.json 保留原有核验等级。selected_claims 表示只读所列公开权利要求；metadata_verified 仅确认登记或书目信息，非法律结论。完整 claim chart、同族、法律状态和新颖性/FTO 均待独立 IP 审查。
