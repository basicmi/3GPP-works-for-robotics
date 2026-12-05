# Robot Traffic Contract（V0.2）

统一业务输入契约：docs/data/traffic-profiles.json。数据为合成场景，不是 3GPP KPI 或真实 VLA 测量。

| 字段 | 定义 |
|---|---|
| id / provenance / source | 稳定场景 ID、synthetic/measured/derived 与可追溯来源 |
| ue_count / deployment | UE 数量、本地/edge/split 推理（本版只定义远端闭环） |
| arrival | 周期、抖动上界；后续引入 burst trace 与关联到达 |
| ul_bytes / dl_bytes | 应用 payload 字节，不含无线开销 |
| compute | constant 或 triangular 服务时间，单位 ms；暂不含独立 GPU queue |
| deadline_ms | 从 observation 到 response 的应用时限 |
| action_step_ms / actions_remaining | 动作缓冲；用于约束实际有效时间 |
| guard_ms | 保护时间及其他简化开销 |
| seed | 可复现随机种子 |

有效闭环预算 = min(deadline_ms, action_step_ms × actions_remaining) − guard_ms。真实业务可能提前取消，不能依赖此公式保证机器人安全。

## 三个参考场景
R1 单机器人 edge VLA，R2 多机器人密集业务，R3 split inference。仅为仿真输入。V0.3 才实现多 UE 资源争用、独立计算队列、调度及随机到达过程。当前不计算无线吞吐或实验增益。

## 后续 trace 契约
每个事务需记录 UE ID、transaction ID、observation timestamp、UL ready/start/end、compute queue/start/end、DL ready/start/end、deadline、cancel/expire reason、baseline 和 run ID。记录时钟基准及丢失字段；计算时延和排队时延分开。保留原始 trace 与派生统计 provenance。
