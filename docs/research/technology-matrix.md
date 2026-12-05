# NR / 6G 技术演进矩阵

本矩阵是 V0.2.3 对既有研究文档和证据登记册的结构化索引，不是新完成的原始 TDoc 调研。NR 描述为技术基线摘要，具体版本、适用条件与条款按关联证据核验；6G 列为研究方向或候选线索，不能解释为已达成 agreement。本文所有新增设计均处于 hypothesis。

## 使用方法
在前端 Technology Explorer 选择技术模块、研究方向及证据核验状态，进入模块详情可查看基线、候选、问题、验证条件和原始证据。核验状态从 evidence.json 读取，不在矩阵中重复维护。

| 模块 | NR 基线 | 6G 研究线索 | 研究 ID |
|---|---|---|---|
| Initial Access | SSB、PRACH、2-step/4-step RA；已连接 UE 的 SCell activation、同步与恢复 | 稀疏或按需同步信号；Anchor-assisted carrier preparation | A5 |
| DL Control | PDCCH、CORESET、Search Space、DCI；Cross-carrier scheduling 与监测配置 | Modular / container DCI；Two-stage DCI、多 TB/载波与联合 UL/DL 调度 | A1、B5、C1、C2 |
| UL Control | SR、BSR、DSR、PHR；PUCCH/UCI 与已有 grant/CG | 多比特或预测型 SR；小载荷 UCI、SR 与其他 UCI 的组合 | B1、C3 |
| Scheduling & CG | Dynamic grant、CG、SPS；XR 多 occasion 与资源释放相关机制 | 多时隙、多 TB、多载波调度；Joint UL/DL 候选设计 | B4、C1、C3、C4、C5 |
| HARQ & TB Lifecycle | 异步自适应 HARQ、NDI、RV、soft buffer；MAC PDU 组装与 PDCP discard | HARQ 过程和反馈简化方向；多载波上下文组织待研究 | A2、B2、B3、C4 |
| MIMO & Reference Signals | UL codebook / non-codebook、SRS；DMRS、Multi-TRP 等传输能力 | UL DMRS/OCC、跨 slot PUSCH 的研究线索；参考信号共享与刷新机制候选 | A3、A4、B3 |
| Spectrum Aggregation / SCMC | CA、SUL、cross-carrier scheduling；Serving cell 与 HARQ 实体关联 | SCMC / virtual cell 候选框架；Anchor/non-anchor 与跨载波映射研究线索 | A2、A4、A5 |
| Duplex / SBFD | TDD/FDD 与 Rel-19 SBFD；半双工 UE 的收发限制 | Native duplex symbol、灵活资源组织候选；UL/DL carrier association 研究线索 | A1、A2 |
| Power Saving | C-DRX、PDCCH skipping、SSSG switching；SCell dormancy 与已有节能配置 | LP-WUS、on-demand signal 研究方向；更灵活的控制监测候选 | A5、C2 |
| Coverage & UL Power | 功率控制、PHR、PUSCH/PUCCH repetition；SUL、低码率、DFT-s-OFDM 等能力 | 新频段链路预算与 UL 波形/参考信号研究；多载波功率控制的适用条件待核验 | A4、A2、B3 |

## 验证原则
### Initial Access
机器人通常维持连接；问题是宽带载波从低活跃状态恢复的准备延迟，不是每次推理重新随机接入。

候选评估：分别量化激活、同步、TA、beam readiness；对照保持活跃载波的能耗。

停止条件：若现有载波激活和跟踪过程满足 burst 期限，不新增接入过程。

KPI：激活与同步准备时间、失败恢复、能耗。实验：E02。

### DL Control
持续 UL 与 DL 控制监测冲突；复杂控制信息可能增加紧急小数据的交付时间。

候选评估：比较紧凑单阶段与两阶段控制路径；明确第二阶段失败时的回退、监测机会和独立可执行 grant。

停止条件：若已有 DCI 配置组合能在同等控制资源下满足期限，不添加新格式。

KPI：PDCCH BLER、blocking、控制比特、调度时延。实验：E08。

### UL Control
缓冲数据的 DSR 不等于未来 encoder 输出或整个推理事务的动态无线预算。

候选评估：研究数据预计到达窗口和期限的量化表达，优先复用 SR/UCI；比较 MAC CE 与 L1 指示。

停止条件：若优化后的 DSR、预测型 SR 或 CG 已达到同样收益，则不引入新信号。

KPI：SR-to-grant、误分类、控制开销、空闲预留。实验：E05、E11。

### Scheduling & CG
结果生成时间不确定，固定 DL offset 或周期性资源可能浪费资源或错过时限。

候选评估：区分 soft monitoring window 与 hard reservation；定义实际 occasion 激活、资源选择与取消。

停止条件：先与有预测能力的动态调度、优化 SPS/CG 比较；仅证明实现算法不足时才考虑协议增强。

KPI：按时交付、资源利用率、响应等待、取消开销。实验：E07、E09、E11、E12。

### HARQ & TB Lifecycle
数据已经进入 HARQ 后可能失效；停止调度不等于发送接收双方同步释放，混合期限 TB 还可能损害其他业务。

候选评估：研究 validity、abort/replace、迟到反馈、NDI 与跨载波状态；评估 deadline-homogeneous TB。

停止条件：若常规停止重传及现有进程复用已经满足需求，不新增 expiry 信令。

KPI：按时成功率、废弃资源、进程占用、状态失配。实验：E06、E12。

### MIMO & Reference Signals
突发感知数据到达之前，网络可能尚未完成 sounding、rank/precoder 和资源准备。

候选评估：比较 AP SRS 与 burst-coupled preparation，约束相位连续性、信道变化及功率。

停止条件：若现有 SRS trigger 与调度配置已提供相同准备能力，不定义新的 RS。

KPI：UL goodput、RS overhead、信道估计误差。实验：E03、E04、E06。

### Spectrum Aggregation / SCMC
控制、覆盖与大带宽数据的功能不同；多载波切换时需要保持控制可靠性与 TB 身份。

候选评估：比较功能型载波分工、按需激活和跨载波 HARQ 上下文；验证 RF 并发与功率预算。

停止条件：若现有 CA/SUL 与优化调度能实现同样增益，不把功能分工单独标准化。

KPI：激活开销、控制时延、边缘吞吐、软缓冲状态。实验：E02、E04。

### Duplex / SBFD
宽 UL 可能与自身关键 DL 控制接收冲突；gNB SBFD 不代表同一 UE 可同时收发。

候选评估：在同频谱和功率约束下对照 UL-heavy TDD、SBFD、监听 gap 与异频 anchor；检查 CLI 和 RF 能力。

停止条件：若现有 TDD/SBFD 配置与监测 gap 足够，不引入新的双工符号或信令。

KPI：UL goodput、DL deadline miss、CLI、控制可达率。实验：E01。

### Power Saving
计算等待期可能存在节能窗口，但其他业务、HARQ、移动性与提前完成事件可能要求保持可达。

候选评估：比较连续监听、优化 DRX 和计算完成触发 WUS；考虑误唤醒、漏检、主接收机启动及 fallback。

停止条件：同等按时可靠性下若优化 DRX 已足够，则无需新的计算感知信令。

KPI：接收机能耗、wake latency、miss、false wake。实验：E10。

### Coverage & UL Power
固定总发射功率下扩大带宽会降低平均 PSD；关键控制和持续上行可能受 RF/热限制。

候选评估：建立总功率、带宽、链路预算与重复传输的联合评估；区分不同 UE 能力。

停止条件：若现有功率控制、载波选择及重复传输即可满足要求，则不新增 PHR 或波形机制。

KPI：cell-edge goodput、发射功率、能耗、覆盖。实验：E04、E06。

## 数据维护
docs/data/technology-matrix.json 是结构化模块索引，所有研究、概念与证据 ID 均须存在。Markdown 本页为 V0.2.3 对照快照；更新模块时同步此页或重新生成，避免分歧。原始研究报告保持不变。
