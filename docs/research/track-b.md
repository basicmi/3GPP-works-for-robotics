# B · Deadline-aware PHY/MAC

## 问题定义
传统平均时延或 BLER 不等于按时交付。剩余时限可能因动作缓冲、推理排队、环境变化而动态改变。XR DSR 和 delay-aware LCP 是基线；新机制必须证明现有报告、调度和丢弃能力不足。

## B1 · Deadline-aware SR / UCI（P1）
传统 SR 可能经历 SR→grant→BSR/DSR→data grant；已有 CG 时可省略。6G 多比特 SR 与预测 SR 已经有候选设计。
候选 RVI：2-bit 紧迫度，门限由 RRC 配置，例如 >40 ms、10–40 ms、3–10 ms、<3 ms。量化剩余无线预算时需考虑计算尾部与时钟基准。
实现比较：多比特 SR 字段、不同 SR resource、sequence index、MAC CE。评估 miss、false alarm、误分类、SR-to-grant、覆盖与控制开销。优先复用计划中的 UCI/PUCCH，而非新增信道。

## B2 · Deadline-bounded HARQ / TB Lifecycle（P0）
数据已进入 MAC PDU 与 HARQ 后，PDCP discard 不等于 TB 可以单方面取消。若下一次重传晚于有效期，应研究发送接收两端的同步释放，而不是仅优化 gNB scheduler。
状态：Idle → Initial Tx → Waiting → Success / Retransmit / Expired → Release。
- RRC：validity profile、时间参考、默认行为。
- MAC：HARQ process 与有效期关联，CG timer、NDI、过期处理。
- PHY：是否需要 abort/replace 指示，feedback timing、soft-buffer 清理。
- 异常：丢失取消指示、迟到 ACK/NACK、process ID 复用、跨载波迁移、handover/reset。
- 混合 TB：5 ms 图像、20 ms IMU、500 ms 日志混装时，终止整个 TB 可能损害其他数据。研究 deadline-homogeneous MAC PDU 构造、padding 与公平性。
Gate：强基线可以由 gNB 不再调度过期 TB 时，显式状态协议的额外增益是什么？评估 on-time delivery、浪费资源、HARQ occupancy、状态失配。

## B3 · Reliability Profile（P1）
候选配置：效率优先（常规 HARQ）、时延优先（有限重传）、紧急（稳健首次传输、预配置重复或空间冗余）、不可行（本地降级）。MCS 仍由实现决定。对照 NR 的 DCI、TDRA、repetition、multi-TRP；如可组合则无需新 profile。
指标：在相同资源成本下按时成功概率、覆盖、干扰及控制开销；不能用独立失败假设代替真实 HARQ soft combining。

## B4 · Elastic CG（P1）
对照 XR 多 PUSCH occasions、unused occasion indication。候选增量：动态 grant validity window、不同大小候选资源、提前/延迟完成时的选择、低开销释放及回退动态调度。明确 UE 专属、共享和网络授权资源，否则多 UE 碰撞会损害确定性。

## B5 · Latency-class-dependent DL Control（配套）
6G modular/container/two-stage DCI 的候选结构需核验。比较紧急 compact single-stage 与复杂多载波 two-stage；第一阶段是否能独立给出无歧义的最小 grant，第二阶段失败时是否有 fallback。评估 blind decoding、blocking、coverage、PDCCH BLER、processing timing。

## 仿真
E05：SR/DSR vs RVI；E06：HARQ validity 与混合 TB；E07：CG window；E08：DCI 路径。应记录 deadline miss、连续失败分布、AoI、资源利用率。失联时机器人使用独立安全策略，PHY 可靠性不等于功能安全。
