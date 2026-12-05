# C · Inference-aware Radio

## 问题定义
Inference，不是 Interference。适用于边缘 VLA 或 split inference；完全本地 VLA 不需要该无线闭环。事务包含 UL request、可变计算/排队、DL response 及共同 deadline。新目标是整个事务按时完成的概率，而非独立 UL/DL 吞吐。已有 joint UL/DL scheduling、predictive SR、WUS 等候选，不应重复发明。

## C1 · Conditional DL Response Window（P0）
在 UL 调度时配置未来的 DL response window，但结果尚未产生且计算时间不确定。
| 方案 | 过程 |
|---|---|
| 固定 offset | 适合计算时间稳定 |
| Response window | UE 在约定窗口监听 |
| Completion-triggered grant | 结果就绪后触发调度 |
| Conditional preconfigured PDSCH | 从预配置候选中明确激活实际资源 |

必须定义如何获知实际 occasion、MCS/TBS、DMRS、HARQ ID、feedback timing，以及窗口未命中或提前返回的 fallback。不能让 UE 无约束盲找 PDSCH。软窗口只约定监听；硬预留资源成本更高，应分别比较。
候选 modular DCI functionality group：profile index、短 context ID、window index、validity class、monitoring profile。具体比特数待控制开销仿真，稳定字段放 RRC。与 NR SPS、动态调度以及 6G joint UL/DL 的最优组合比较。

## C2 · Compute-aware PDCCH Monitoring / WUS（P0）
UL 完成到 DL 结果就绪之间可能有节能窗口，但仅在无其他业务或存在可靠低功耗唤醒路径时成立。
状态：Upload/Active → Compute Wait/Reduced Monitoring → Response/Active；超时或异常恢复正常监听。
- UL grant 或后续控制指示预计监听窗口。
- 低密度 search space、PDCCH skipping 与 LP-WUS 优先复用。
- Completion-triggered WUS：结果就绪或即将就绪时唤醒主接收机；必须考虑 WUR missed detection、false wake、启动时间、PDSCH timing 和 fallback。
- 其他事务、紧急消息、UL HARQ、移动性与测量不能被忽略。
指标：同等事务按时成功率下的 modem 能耗、wake latency、监听次数、误唤醒，不能把接收机节能等同整机节能。
示例：计算等待 80 ms、活跃 500 mW、休眠 30 mW、guard 10 ms、切换 1 mJ，连续监听 40 mJ，候选 8.1 mJ。仅示意，实际对照 DRX/WUS 优化基线。

## C3 · Computation-triggered Predictive UL Access（P1）
端侧 encoder 计算时提前准备 grant、SRS 与载波。传统耗时 Tlocal+Trequest+TUL；理想并行 max(Tlocal,Trequest)+TUL。预测 SR/BSR 已有 prior art，重点是计算完成分布、窗口选择与误预测资源释放。
候选信息：预计 burst size、earliest/latest ready time、confidence、transaction deadline；用量化 profile 减少信令。研究提前完成、延后完成、取消、共享资源碰撞与跨 UE 相关突发。

## C4 · Transaction Context / Cancellation（P0）
应用事务 ID 不等于 HARQ ID。通过短 RAN-local context 关联多个 UL TB、DL response、窗口与监听状态；避免把应用完整 ID 塞入每个 PHY PDU。
新观测替换旧事务时，应用取消、RAN 释放未使用资源、在途 HARQ 一致结束、服务器决定停止旧推理。定义 ID 作用域、代际/复用、乱序、丢失取消、handover/reset、fallback。SA2/SA6 负责计算侧信息与授权，RAN2 负责上下文、RAN1 研究必要信号和时序。

## C5 · Stochastic Compute-aware Scheduling（配套）
计算排队和推理时间为分布，与通信资源可能相关。优化 deadline miss + radio cost + compute cost；不能简单相加各阶段 P99。先比较仅在 gNB 内部的优化实现，再证明新增接口信息的必要性。
可能的信息：expected completion window、remaining deadline、reservation validity、completion/cancellation。不要标准化 GPU 调度算法。

## 统一候选过程
1. Predictive SR / urgency。
2. Transaction DCI / profile。
3. SRS 与载波准备。
4. UL observation。
5. Edge compute；完成时间窗口（需系统架构接口）。
6. 等待阶段可降监听。
7. Result ready → WUS / grant。
8. DL action chunk 与 HARQ。
9. 完成或取消，回收资源。

## 仿真
E08：joint DCI；E09：response window；E10：WUS；E11：预测 UL；E12：cancel。先做不预留 PDSCH 的轻量监听窗口，再比较硬预留、多载波和 WUS，避免将理想计算预测当作免费信息。
