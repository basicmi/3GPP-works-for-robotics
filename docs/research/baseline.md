# NR 与 6G 基线

## 状态分类
Normative：已发布规范中的能力，仍需固定 Release/版本及条款。Study：TR 或会议研究。Proposal：公司 TDoc 或 FL summary 中候选方案。Hypothesis：本项目建议。下表为初步研究索引；尚未逐份核验最新 6G 原始 TDoc 与 agreement，不能将候选当作结论。

| 模块 | NR 基线 | 6G 待跟踪 | 研究缺口 |
|---|---|---|---|
| Initial access | SSB、PRACH、2/4-step RA、SDT | 稀疏/按需同步、anchor-assisted | 宽带载波准备而非反复接入 |
| DL control | CORESET、Search Space、DCI、cross-carrier scheduling | DCI container、modular/two-stage DCI、多 TB/载波 | 可变时延响应、紧急控制 |
| UL control | SR、BSR、DSR、UCI、PUCCH | 多比特/预测 SR、小载荷序列设计 | 事务剩余预算、预测不确定性 |
| Scheduling | dynamic、CG/SPS、多 occasion XR | 多 slot/TB/carrier、joint UL/DL | 条件窗口、资源撤销 |
| HARQ | 异步自适应、NDI/RV、CG 定时器 | feedback/过程简化、聚合 | 有效期、跨载波状态 |
| MIMO | SRS、UL codebook/non-codebook、multi-TRP | UL DMRS/OCC、rank/precoding | burst 前准备、遮挡 |
| Aggregation | CA、SUL、UL Tx switching | SCMC/virtual cell、anchor/non-anchor | 功能分工、统一上下文 |
| Duplex | TDD/FDD、Rel-19 SBFD | native duplex/灵活资源 | UL dominant、同 UE RX/TX 限制 |
| Power saving | DRX、PDCCH skipping、SSSG、SCell dormancy | LP-WUS、on-demand RS | 计算阶段监听与激活 |
| Coverage | PUSCH/PUCCH repetition、功率控制、低码率 | 新频段/链路预算 | 关键控制可靠性、宽带功率约束 |

## NR XR / URLLC 的复用
XR PDU Set / PSDB、DSR、增强 CG、delay-aware LCP 及流量辅助信息是重要强基线。动态期限报告和多次 CG 机会并非本项目首次提出。URLLC 的优先级、短时域分配、repetition、multi-TRP 与 PDCP duplication 提供不同层次的冗余。比较时须固定 UE 能力和同等资源成本。

## 规范入口
- TS 38.211（物理信道与调制）、38.212（复用与编码）、38.213（控制过程）、38.214（数据过程）、38.321（MAC）、38.331（RRC）。
- TR 38.901：信道模型，包括 Indoor Factory；机器人关节、自遮挡扩展待测量。
- TS 22.104、22.261、TR 22.870：服务需求与 6G 用例；候选指标须注明版本。
- TR 38.760-1 / -2：6G RAN1 / RAN2 研究。具体候选状态见证据登记册。

## 基线层级
B0：NR Rel-15/16；B1：NR Rel-18/19/20 优化机制；B2：固定一组有明确来源的 6G 候选组合；B3：B2 + 新机制。若 B2 已可满足需求，停止新增规范设计。实现算法应在 B1/B2 中合理优化，而非使用人为弱基线。
