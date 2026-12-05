# 标准与证据登记册

截至 2026-12-04 的讨论整理。以下是检索线索而非已逐项核验的规范结论。后续需记录版本、会议、原始文件 URL、段落、状态（agreement / working assumption / proposal / normative）及核验日期。第三方索引仅用于导航。

## 官方入口
- [RAN1 TDoc archive](https://www.3gpp.org/ftp/tsg_ran/WG1_RL1/)
- [RAN2 TDoc archive](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/)
- [3GPP specification portal](https://portal.3gpp.org/)
- [TR 38.760-1](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=4448)
- [TR 38.760-2](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=4474)
- [Rel-19 XR MAC CR lead](https://portal.3gpp.org/DesktopModules/CRs/CrDetails.aspx?CrId=578878)

## TDoc 阅读队列（待原文复核）
| TDoc | 会议 | 主题线索 |
|---|---|---|
| R1-2601573 | #124 | SCMC、duplex、DL/UL decoupling |
| R1-2600298 | #124 | SCMC、native duplex symbol |
| R1-2603347 | #124bis | modular DCI、多载波 |
| R1-2603348 | #124bis | scheduling、joint UL/DL |
| R1-2603421 | #124bis | two-stage DCI、monitoring |
| R1-2601048 | #124 | UL control、HARQ |
| R1-2601938 | #124bis | predictive SR |
| R1-2600124 | #124 | SR/UCI |
| R1-2603018 | #124bis | UL DMRS、跨 slot |
| RAN1#126/#126bis/#127 | 2026 | 最新 agreements 与 FL summaries |
| RAN2 对应会议 | 2026 | MAC/RRC、SCMC、CG、DSR |

## 需求与机器人证据
TR 22.870、TS 22.270 草案、TR 38.914、TS 22.104、TS 22.261 是重点。前序讨论引用的摄像头 UL 80–400 Mbps、LiDAR 27.6 Mbps、行动规划 DL 0.1–2 Mbps 和候选时延为研究线索，需核查 TR 原文版本及括号状态，不能直接作为规范要求。
- [Physical Intelligence](https://www.physicalintelligence.company/)：Real-Time Action Chunking 研究入口。
- [LeRobot](https://github.com/huggingface/lerobot)：异步推理实现与 trace 采集入口。
- [OpenPI](https://github.com/Physical-Intelligence/openpi)：开放 VLA 模型与推理实现。
- ITU-T F.748.66：具身智能系统框架，待核查版本。

## 证据记录模板
ID、claim、document ID、version/date、section/page、official URL、status、verified_by/date、related research IDs、notes。待核验不能标记 normative 或 agreement。仅保存合法可公开材料，避免上传受限会议文件。
