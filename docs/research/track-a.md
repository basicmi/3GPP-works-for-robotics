# A · UL-centric Radio

## 问题定义
1 MB 感知数据要求 20 ms 上传，理想有效速率为 400 Mbps。小量 DL 动作和调度控制不能因提高 UL 占比而被饿死。需同时评估 UL goodput、DL tail latency、控制信道可达性与 UE 发射能力。

## A1 · UL-dominant SBFD / Protected DL Control（P0）
NR Rel-19 SBFD 基础是 gNB 在不同子带同时收 UL、发 DL；不代表同一 UE 能同时收发。6G native duplex symbol、灵活子带边界仍需对照研究。
- A1.1：宽 UL / 窄 DL 子带结构，与固定 TDD 和现有 SBFD 比较。
- A1.2：动态边界配置，研究 DCI 生效时间、guard band、CLI 与资源映射。
- A1.3：保护型 DL 控制岛。半双工 UE 使用 UL 中插入监听 gap；异频 anchor 或 UE-side SBFD 需并发 RF 能力。
- A1.4：按截止时间提供 DL opportunity；避免侵占正在发送的 PUSCH 或造成不可预测取消。
- A1.5：同 UE 双工的自干扰、接收机动态范围、功耗及 band combination。

PHY：CORESET/Search Space、PDCCH/PDSCH、DMRS/SRS 在 SBFD 的映射、取消时序。MAC：冲突优先级、UE capability、资源配置。RAN4：CLI、RF 自干扰及接收性能。
Gate：比较相同频谱和功率下的 UL 容量、PDCCH miss/blocking、DL P99/P99.9、UE 能耗。

## A2 · Function-oriented SCMC（P0）
NR CA 的 serving cell 与 HARQ entity 有结构性绑定。6G SCMC/virtual cell 可能提供统一调度和跨物理载波资源映射，但不是已冻结规范。
| 载波功能 | 用途 |
|---|---|
| Control anchor | 可靠 PDCCH/UCI、关键 DL |
| Wideband UL | 视觉、点云、tensor |
| Robust UL | 关键状态、覆盖补充 |
| Opportunistic | burst 时按需容量 |

研究统一 carrier set、跨载波资源选择、anchor 同步与 TA、激活状态及功率预算。候选 Cross-carrier HARQ mobility：遮挡后将相同 TB 迁移到另一载波，需明确 HARQ ID、NDI/RV、TBS、rate matching、soft buffer、feedback 与目标载波时序。已有跨载波重传专利，不能宣称通用方案新颖。非共站场景额外评估状态共享延迟。

## A3 · Burst-coupled SRS / PUSCH（P1）
NR 已有 periodic/SP/AP SRS；增量是预计 burst、载波激活、SRS、rank/precoder 和 PUSCH 的联合准备。候选 profile 包含 burst window、SRS set、carrier set、PUSCH occasions、fallback。
- 评估多机器人同步突发下 UL MU-MIMO 配对和 sounding 成本。
- 跨 slot PUSCH 的 DMRS sharing、refresh RS、动态密度需满足相位连续、信道估计误差与功率约束。
- 比较独立 SRS trigger 与联合 profile，量化控制比特、RS overhead 和 goodput。

## A4 · Power-aware Wideband UL（P1）
固定总功率下，均匀分配带宽从 100 增至 400 MHz，平均 PSD 下降约 6 dB。大带宽不自动意味着高吞吐。
研究多载波功率分配、PHR 表达、低 PAPR DFT-s-OFDM、多层传输、multi-TRP UL reception、热约束及持续发射能力。应与现有功率控制、UL switching、coverage enhancement 比较。

## A5 · On-demand UL Carrier（配套）
在 anchor 上维持必要连接，在 burst 前激活宽带载波并完成同步、TA、beam、SRS；预测失败后释放。对照 NR SCell activation/dormancy 和 6G on-demand signal。不是每次推理都重新 PRACH。
Gate：唤醒与同步延迟是否抵消节能；按期限统计可用资源、失败回退与空闲开销。

## 仿真
E01：TDD / SBFD / UL-dominant；E02：CA / SCMC / functional carrier；E03：SRS baseline / burst-coupled；E04：coverage 与功率。全部先建立强基线，后进行链路级 PDCCH/DMRS、RF CLI 和系统级多 UE 评估。
