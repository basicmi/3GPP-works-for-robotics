# 工作组与规范落点

| 工作组 | 研究职责 |
|---|---|
| SA1 | 用例、服务 KPI、任务与通信指标 |
| SA2 | 系统架构、边缘计算、QoS 和事务信息传递 |
| SA3 | 身份、授权、控制数据完整性、防重放与隐私 |
| SA4 | 多模态编码、媒体同步、重要性、数据依赖 |
| SA5 | 通信/计算 SLA、管理和性能监控 |
| SA6 | 应用使能、能力暴露与任务状态 |
| RAN1 | PHY 信号、信道、资源映射、控制/数据过程 |
| RAN2 | MAC/RRC、HARQ 实体、CG、DSR、LCP、上下文 |
| RAN3 | RAN 架构、CU/DU 和跨节点信息 |
| RAN4 | RF、RRM、覆盖、CLI、自干扰、OTA |
| RAN5 | UE 一致性测试 |
| CT | NAS、核心网协议与能力暴露等；按架构分配 |

## 信号与过程矩阵
| 模块 | A | B | C |
|---|---|---|---|
| SSB/Tracking RS | anchor 同步 | 快速恢复 | 按需准备 |
| PRACH | 非首要 | 恢复 | 非每次推理 |
| PDCCH/DCI | protected control | compact urgent grant | transaction profile |
| PUCCH/UCI | burst request | urgency/RVI | predictive SR |
| SRS/DMRS | burst sounding | 稳健参考信号 | 计算期准备 |
| PUSCH | wideband/SCMC | elastic CG | 预测窗口 |
| PDSCH | 紧急 DL | on-time delivery | conditional response |
| HARQ | carrier mobility | validity/abort | transaction lifecycle |
| WUS | carrier activation | urgent wake | completion trigger |
| MAC/RRC | carrier profile | TB/LCP/DSR | context/profile |

## 标准化决策
RAN1 负责物理信号格式、映射与传输时序；RAN2 负责 MAC PDU、HARQ 状态、RRC 配置和资源选择规则的协议部分。调度算法一般由实现决定。每份提案必须明确现有规范条款、缺口、候选信令、状态机、异常处理、能力与兼容性、评价基线。避免把所有应用语义直接引入 PHY。
