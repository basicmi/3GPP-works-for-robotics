# Round 02 · Track B 技术报告

## B1 · 调度信息

TS 38.321 V18.8.0 第 5.4.9 节和第 6.1.3.72 节规定了 DSR 过程和 MAC CE。上报的剩余时间与 LCG 中缓冲 PDCP SDU 的 discardTimer 有关，同时报告延迟关键上行数据量。TS 38.321 V19.0.0 正文区分 Single Entry 和 Multiple Entry DSR，并定义按报告阈值关联的字段。TR 38.760-2 V0.4.0 第 6.2.1.1 节另外讨论 AS 外或尚未生成的数据突发信息，部分时序及配置细节仍处于研究阶段。 [TS 38.321 V18.8.0](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/18.08.00_60/ts_138321v180800p.pdf) · [TS 38.321 V19.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.321/38321-j00.zip) · [TR 38.760-2 V0.4.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.760-2/38760-2-040.zip)

## B2 · Fast ARQ

RAN2 在 R2-2602813 中提出，上行侧偏好由 DCI 显式指示 HARQ 过程失败，随后触发 ARQ 并停止相关 HARQ 重传。R2-2609556 说明，在下行侧将 NACK 或 DTX 误识别为 ACK 时，基于 HARQ 失败的快恢复路径不会触发，恢复仍依赖 RLC STATUS 等路径。这两份联络函记录了工作组立场及对物理层设计的需求。 [R2-2602813](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_133bis/Docs/R2-2602813.zip) · [R2-2609556](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_136/Docs/R2-2609556.zip)

## B3 · PDCCH 与反馈可靠性

PDCCH 专用 CSI 可用于链路自适应。DCI 接收结果反馈直接反映控制信息是否被检测。数据 HARQ-ACK 表达的是数据传输结果。RAN1 的回复 R1-2608728 列出了 UCI 专用物理信道的 NACK-to-ACK 和 DTX-to-ACK 评估指标。TR 38.760-1 V0.9.0 记录的 PDCCH 评估使用了不同 CSI、信道估计和资源配置，解读结果时需保留这些条件。 [R1-2608728](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/TSGR1_126b/Docs/R1-2608728.zip) · [TR 38.760-1 V0.9.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.760-1/38760-1-090.zip)

## B4 · 动态调度、CG 与 SPS

NR 动态授权、上行配置授权和下行 SPS 对控制信令的依赖不同。TS 38.213 V18.9.0 第 9.3.1 节规定 UTO-UCI 如何报告同一 CG 配置中的后续未用机会，第 10.2 节定义 DL SPS 与 UL Type 2 授权的 PDCCH 验证过程。6G 研究中的支持范围和可能的激活方式见 RAN2 的 Grant Types 联络函。 [TS 38.213 V18.9.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.213/38213-i90.zip) · [RAN1 收件 R1-2605185](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/TSGR1_126/Docs/R1-2605185.zip)

## B5 · DCI 架构

RAN1 #127 会话笔记记录了 DCI 容器尺寸的工作假设，也区分两阶段 DCI 的首段盲解和后段接收。RAN1 在正式回复中说明，可在配置的 non-fallback UL DCI 中加入用于服务区分的指示，并建议尽量减少位数。字段粒度和具体用途仍需后续规范工作。 [R1-2609120](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/TSGR1_127/Docs/R1-2609120.zip) · [R1-2610953](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/TSGR1_127/Docs/R1-2610953.zip)

[返回研究进展](#research-progress)
