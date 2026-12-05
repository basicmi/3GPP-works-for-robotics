# 评估体系与实验计划

## 场景
R1 单机器人边缘 VLA；R2 密集工厂集群；R3 AMR；R4 双机器人操作；R5 远程操作；R6 动态遮挡。首批 R1/R2 优先。
## 参数扫描（研究假设）
| 参数 | 范围 |
|---|---|
| UE 数量 | 1、10、20、50、100 |
| UL 感知速率 | 5–400 Mbps |
| 摄像头 | 1–8，10–60 fps |
| 传感器周期 | 1–100 ms |
| 计算延迟 | 20–300 ms，含可变排队 |
| Action chunk | 1–50 steps，5–50 ms/step |
| DL | 0.1–2 Mbps 起步，按模型测量 |
| 负载相关性 | 独立、同步 burst、事件触发 |
| 本地计算比例 | 0–100% |

## 实验矩阵
| ID | 对比 | KPI |
|---|---|---|
| E01 | TDD / SBFD / UL-dominant | UL goodput、DL deadline miss |
| E02 | CA / SCMC / functional carrier | activation、控制延迟 |
| E03 | SRS / burst coupled | UL goodput、RS overhead |
| E04 | 固定/动态载波与功率 | 覆盖、能耗 |
| E05 | SR/DSR / multi-bit / RVI | request-to-grant |
| E06 | HARQ / bounded lifecycle | on-time delivery、浪费 |
| E07 | XR CG / elastic CG | grant utilization |
| E08 | independent / joint / conditional DCI | blocking、开销 |
| E09 | DL dynamic / offset / window | response latency、预留效率 |
| E10 | DRX / WUS / compute-aware | modem energy、miss |
| E11 | predictive BSR / compute-aware | UL start delay、误预测 |
| E12 | discard / transaction cancel | 无效资源与状态一致性 |

## KPI
PHY BLER/SINR/频谱效率；MAC latency、jitter、连续失败；事务 deadline miss、AoI at action execution、动作缓冲耗尽；任务成功率、完成时长、能耗。按时成功必须同时满足成功交付及 deadline。任务级 KPI 作为额外验证，不能直接代替 PHY 合规指标。
尾部可靠性：报告置信区间与样本量；独立零失败样本的 95% 上界约为 3/N，1e-5 需要约 30 万独立样本，相关失败需其他统计方法。

## 仿真架构
Robot trace generator → compute queue → transaction controller → PHY/MAC event engine → RF/energy model → evaluation。后续闭环连接 MuJoCo/Isaac Sim/ROS 2 与真实 VLA trace；无线结果反馈到机器人。
V0.1 仅提供解析时延/容量计算器与可复现数据契约，不是 NR/6G 系统级仿真。未来离散事件模型应保留可替换 scheduler、可配置 seeds、baseline 版本、channel/RF 模型和原始 trace。
## 实验交付
每次实验独立目录，包含 config、seed、代码 commit、输入 provenance、原始输出、summary、命令与限制。禁止用合成结果冒充实测。
