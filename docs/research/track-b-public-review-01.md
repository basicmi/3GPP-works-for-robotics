# Track B · 公开标准资料核查 01

核查日期：2026-12-05。本记录仅整理已经公开的标准及公开讨论资料，不包含本项目的原创设计、技术缺口评估、候选方案或专项实验结果。版本为本次实际取得的版本，不声称是所有规范的最新版本。6G 原始会议附件尚未取得，二手索引不能替代原文或批准后的会议报告。

## 1. NR 规范条款（已阅读 PDF 正文与相关页面）

| 规范 | 版本 | 条款 / 印刷页 | 公开技术事实 |
|---|---|---|---|
| [TS 38.321](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/19.04.00_60/ts_138321v190400p.pdf) | V19.4.0 (2026-09) | 5.4.9, 6.1.3.72; pp.105–106, 325–326 | DSR 以 PDCP 丢弃计时器为时间依据；支持 Single Entry 和 Multiple Entry MAC CE。多个配置门限可表达 LCG 内不同剩余时间的数据量。无法安排报告资源时，按规定条件触发 SR。 |
| TS 38.321 | 同上 | 5.4.2.2; p.82 | UL HARQ process 关联 buffer；新传与重传按照相应授权和配置执行。 |
| TS 38.321 | 同上 | 5.8.2; p.122 | Type 1 CG 的授权来自 RRC，Type 2 CG 的授权及激活涉及 L1；两种类型均支持配置 multi-PUSCH CG。 |
| [TS 38.322](https://www.etsi.org/deliver/etsi_ts/138300_138399/138322/19.03.00_60/ts_138322v190300p.pdf) | V19.3.0 (2026-08) | 5.3.3.3–5.3.4; pp.21–22 | AM RLC Poll/STATUS、t-PollRetransmit、t-Reassembly、t-StatusProhibit 及下层传输机会影响反馈与恢复过程。STATUS 还涉及接收端丢弃情况。 |
| [TS 38.212](https://www.etsi.org/deliver/etsi_ts/138200_138299/138212/19.03.00_60/ts_138212v190300p.pdf) | V19.3.0 (2026-04) | 6.3.2.1.3A, 6.3.2.1.4; p.115 | UTO-UCI 及其与 HARQ-ACK 联合编码的适用规则已有明确条款。 |
| TS 38.212 | 同上 | 7.3.1.0; p.146 | DCI size alignment 涉及监测尺寸数量及特定 format 的尺寸区分。 |
| [TS 38.214](https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/19.02.00_60/ts_138214v190200p.pdf) | V19.2.0 (2026-02) | 5.1.3.1; p.37 | PDSCH 调制编码选择取决于配置及 DCI 等条件，包括低频谱效率 MCS table 和 SPS 相关配置。 |
| TS 38.214 | 同上 | 6.1.2.1.1; p.246 | PUSCH TDRA 表规定时间域资源及 K2、S、L 等参数。 |

## 2. 官方公开 CR 与工作组报告

- [TS 38.321 CR 1953 / R2-2408798](https://portal.3gpp.org/DesktopModules/CRs/CrDetails.aspx?CrId=546499)：登记状态为 Postponed。其变更理由讨论 Rel-18 XR multi-PUSCH CG 与 NR-U 多授权机制的区别，包括 UTO-UCI 和 CG-UCI。此记录只能用于理解讨论背景，不能作为获批规范依据。
- [RAN#113 Working Group Reports](https://www.3gpp.org/news-events/3gpp-news/ran113-reports)：RAN2 主席报告（RP-261579）指出 Rel-20 XR 研究阶段结束，Burst information reporting 将进入规范化阶段。
- [FS_6G_Radio 官方规范登记](https://portal.3gpp.org/Specifications.aspx?WiUid=1080072&q=1)：TR 38.760-1 与 TR 38.760-2 分别由 RAN1、RAN2 负责；本次登记所列为 draft。

## 3. 6G 公开讨论索引（原文未核验）

以下来源是第三方摘要、非官方 TR 转录或公司公开技术文章，不构成 3GPP Agreement 的独立核验证据。具体状态、会议日期、LS 编号及原文需回到官方归档。

| 线索 | 来源 | 公开讨论主题 |
|---|---|---|
| RAN2 user plane | [TR 38.760-2 非官方转录](https://itecspec.com/3gpp/38.760-2/s/user-plane) | HARQ/ARQ 交互、UL HARQ 状态、UL contention-based resources、BSR/DSR 统一研究、CG/SPS |
| R1-2601099, RAN1#124 | [第三方索引](https://www.wirelessdiff.com/RAN1/124/tdoc/R1-2601099/) | Qualcomm：HARQ/ARQ、反馈可靠性、软缓冲、UCI 复用 |
| R1-2603072, RAN1#124bis | [第三方索引](https://www.wirelessdiff.com/RAN1/124bis/tdoc/R1-2603072/) | NTT DOCOMO：UL HARQ 状态表达及快速 ARQ、反馈与处理时序 |
| R1-2601582, RAN1#124 | [FL summary #1 第三方索引](https://www.wirelessdiff.com/RAN1/124/tdoc/R1-2601582/) | DCI 架构、时域调度、单阶段与两阶段控制 |
| R1-2603421, RAN1#124bis | [FL summary #4 第三方索引](https://www.wirelessdiff.com/RAN1/124bis/tdoc/R1-2603421/) | Container / functionality groups、监测、DCI 尺寸及调度框架 |
| RAN1#127 | [第三方会议摘要](https://3gppscout.com/meetings/ran1-127/) | DCI 类别和 fallback 调度；原始主席笔记待核验 |
| RAN2#136 | [第三方会议摘要](https://3gpp-explorer.com/articles/ran2-136-calgary-6g-protocols-outcomes/) | Error-tolerant traffic 与 SA4 的协调线索，R2-2609539；TR 38.760-2 v0.4.0，R2-2609256，均待原文核验 |
| 公开公司技术说明 | [Samsung Research: Streamlined, Efficient and Intelligent User Plane Design for 6G](https://research.samsung.com/blog/-Blog-Streamlined-Efficient-and-Intelligent-User-Plane-Design-for-6G) | 快速 UL 调度、业务感知与 HARQ/ARQ 交互的技术背景 |

## 4. 核查范围与限制

RAN1 与 RAN2 的主席笔记、FL summary 原文件、原始 LS 和 TR 草稿 ZIP 未成功取得。官方入口：[RAN1 归档](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/)，[RAN2 归档](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/)。本记录不推定第三方摘要中的方案已获采纳，也不推定其反映最新结论。没有完成专项仿真、新颖性或法律状态审查。既有研究课题状态不因此自动升级。

公开发布遵循仓库 Publication Policy；不在此记录任何未公开的研究机制或验证结果。
