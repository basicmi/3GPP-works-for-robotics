# PHY/MAC Procedure Studio

V0.2.4 提供可逐步浏览的解释性流程。NR 路径是简化示意，并非完整规范消息序列；候选及异常路径均为研究假设，具体原始条款和 TDoc 状态需按证据登记册核验。每个步骤展示逻辑事件、层次、说明与参与者状态快照，横向为参与者，纵向为事件顺序，不代表实际时间。

## 过程目录
### UL Access / Predictive SR
NR 基线：NR SR/grant/BSR：示意未配置可用 grant 的场景；BSR 可与数据复用，不一定需要额外 grant。

候选：未来数据到达前申请候选资源；具体预测 SR 字段和资源有效期待研究。

关联：B1、C3；E05、E11。

- NR · 动态请求： Data ready → SR / PUCCH → UL grant / DCI → PUSCH · BSR + data。结果：数据送达
- 候选 · 预测命中： Encoder running → Predictive request → Conditional UL window → Data ready → PUSCH。结果：资源准备与计算重叠
- 异常 · 预测超时： Predictive request → UL window → Window expired → Release window → SR after data ready → New grant → PUSCH。结果：释放旧窗口，回退动态请求

### Configured Grant / Elastic CG
NR 基线：已配置 CG 允许 UE 按配置在适用 occasion 发送；XR 多 occasion 作为强基线。

候选：研究动态有效窗口和候选资源，专属或共享资源需明确。

关联：B4、C3；E07、E11。

- NR · 已配置 CG： CG configuration → Data ready → CG PUSCH。结果：使用周期资源
- 候选 · 弹性窗口： Elastic CG profile → Burst ready → Selected occasion → Unused resource indication。结果：选择已授权 occasion
- 异常 · 窗口不满足： Elastic CG profile → Late burst → SR → Dynamic grant → PUSCH。结果：动态调度回退

### HARQ / TB Validity
NR 基线：示意 UL HARQ：gNB 解码失败后通过重传 grant 指示后续传输；不虚构 NR UL 独立 ACK/NACK 信道。

候选：显式有效期或 abort 需证明比调度器停止重传更有价值，并保证 NDI、软缓冲和进程复用一致。

关联：B2、A2、C4；E06、E12。

- NR · 重传成功： UL grant · NDI → PUSCH · RV0 → Retransmission grant → PUSCH · RV2 → New-data grant。结果：同一 TB 重传
- 候选 · 有效期结束： Grant + validity profile → PUSCH · RV0 → Deadline feasibility check → Abort / expiry indication → Abort confirmation。结果：双方按约定释放
- 异常 · 取消指示丢失： PUSCH · RV0 → Abort indication · lost → Confirmation timeout → Repeat abort → Confirmation。结果：保持旧上下文直到同步恢复

### SBFD / Protected DL
NR 基线：gNB 在不同子带同时 UL 接收及 DL 发送；同一半双工 UE 不因此获得并发收发能力。

候选：研究 UL-heavy 资源布局及 DL 监测 gap，异频 anchor/UE-side duplex 另需 RF 能力。

关联：A1、A2；E01。

- NR · 不同 UE 收发： UL grant → Wide UL PUSCH → UL end。结果：gNB 子带并行
- 候选 · DL monitoring gap： UL schedule + monitoring gap → UL segment 1 → Tx → Rx guard → PDCCH / critical DL → UL segment 2。结果：保护关键控制
- 异常 · 关键 DL 到达冲突： UL PUSCH → Urgent DL ready → Check next gap / deadline → DL at next valid opportunity。结果：等待有效接收机会

### SCMC / Carrier Context
NR 基线：NR CA：跨载波调度不等于同一 HARQ TB 可任意跨 serving cell 迁移。

候选：SCMC 的统一资源上下文属于研究候选；跨载波软合并必须验证编码和接收状态。

关联：A2、A5；E02。

- NR · CA 调度： Carrier configuration → SCell activation / readiness → Cross-carrier grant → PUSCH on cell B。结果：使用目标 serving cell
- 候选 · 跨载波重传： SCMC profile → TB · carrier A → Retransmission on B → TB · carrier B。结果：保留同一 TB 身份
- 异常 · 目标载波未准备： TB · carrier A → Carrier B readiness check → Fallback grant on A → Retransmission on A。结果：保持原上下文，不盲迁移

### Conditional DL Response Window
NR 基线：UL 与 DL 独立动态调度，结果进入 DL 队列后才安排传输。

候选：软响应窗口仅约定监听；实际 PDSCH 仍需要明确 grant。硬资源预留另作实验。

关联：C1、C4、C5；E09、E12。

- NR · 独立调度： UL grant → UL observation → Inference request → Result ready → DL grant + PDSCH。结果：结果生成后调度
- 候选 · 条件响应： UL grant + response window → UL observation → Inference request → Result ready → Actual DL grant → PDSCH action chunk。结果：软窗口内调度
- 异常 · 计算超过窗口： UL grant + soft window → UL observation → Inference request → Window timeout → Late result → Discard stale response。结果：恢复监听或结束失效事务

### DRX / Compute-aware WUS
NR 基线：优化 DRX 或现有监测配置是基线，不以持续监听作为唯一对照。

候选：计算完成触发 WUS 是研究假设，需处理其他业务、接收机启动和误检。

关联：C2、A5；E10。

- NR · DRX 基线： UL request data → Inference request → DRX sleep / on-duration → Result ready → PDCCH + PDSCH。结果：在有效监听时机交付
- 候选 · 完成触发唤醒： UL request data → Inference request → Monitoring profile → Result ready → Completion-triggered WUS → Receiver startup → PDCCH + PDSCH。结果：接收机准备后交付
- 异常 · WUS 漏检： Monitoring profile → Result ready → WUS · missed → Fallback monitoring time → DL grant + data。结果：预配置回退监听

## 数据契约与边界
数据位于 docs/data/procedures.json。每条 path 有稳定 ID 与顺序 steps，步骤含 from/to、signal、layer、detail 和 state。相同参与者的本地事件不是空口信号。状态是解释性快照，不是完备的协议状态机；异常为预设路径，不是概率仿真。后续仿真须另行定义时间、资源、事件守卫、状态转换和重传，不能直接把此数据当作规范或性能结果。系统侧 RAN 与 Edge 箭头仅为逻辑交互，不预设直连接口。
