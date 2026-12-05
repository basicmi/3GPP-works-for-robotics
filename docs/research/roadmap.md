# Roadmap 与研究规范

| 版本 | 目标 | 验收 |
|---|---|---|
| V0.1 | 技术文档、研究门户、证据索引、解析工具与 CI | 导航、链接、数据与测试 |
| V0.2 | TDoc evidence matrix 与 traffic schema | 证据索引、核验分级、研究关联及合成 traffic schema；原文核查持续推进 |
| V0.2.1–0.2.3 | Workbench、概念图谱与技术演进矩阵 | 研究、概念、证据与模块关联 |
| V0.2.4 | PHY/MAC Procedure Studio | 现有过程、候选过程、状态机及异常路径 |
| V0.2.5 | TDoc / Patent Explorer | 专用检索与核验队列 |
| V0.3 | 通用离散事件排队基础设施 | 固定 seed、合成输入、公共基线检查 |
| V0.4 | Deadline HARQ/CG 与状态机 | E05/E06/E07、异常回归 |
| V0.5 | UL-centric SCMC/SBFD | E01–E04、RF 假设 |
| V0.6 | 真实 VLA trace 与闭环验证 | E2E task KPI、复现实验 |
| V1.0 | 研究报告与候选贡献稿 | 强基线、证据、IP review |

## 第一批优先研究
C1 conditional DL response window；C2 compute-aware monitoring/WUS；A2 function-oriented SCMC；B2 transaction-bounded HARQ；A1 protected DL control；C4 cancellation。优先证明现有机制不能满足，而非预设新增信令。

## Contribution 模板
Title、agenda、source/date、problem、traffic assumptions、NR baseline、6G agreement/proposal、gap、candidate signal/procedure、state machine、exception/fallback、UE capability/RF、evaluation、prior art、open issues、proposed text。公开提案前进行 IP 审核。

## 代码和数据治理
Markdown 是知识源，前端读取同一文件。研究 ID A/B/C、实验 ID E01–E12 保持稳定。数据必须注明 synthetic / measured / derived、单位、来源、许可证或使用限制。仿真结果需关联代码 SHA 和配置。不要上传未经授权的 TDoc、客户数据、密钥或私有创新材料。

## 公开发布边界
本仓库只允许已公开且获授权的资料、通用基础设施和中性基线。潜在专利内容及任何未确认可公开的研究、实现和结果均不得上传，包括未合并分支、PR、CI 日志和 Pages。后续研究路线不等于公开交付范围；需在经批准的私有环境完成非公开部分。历史内容需单独审查。

## PR 规则
每次独立 PR；CI 验证 JSON、文档路径、相对链接、脚本语法、基础数值测试。浏览器 smoke test 覆盖新增交互；合并前检查内容及部署。未经核验的证据保持 pending。项目暂未指定开源许可证，公开可读不意味着授予任意再利用权限。
