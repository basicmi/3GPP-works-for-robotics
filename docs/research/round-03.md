# Round 03 · Rel-19 RLC 恢复与计数

## 已发布规范

TS 38.323 V19.1.0 定义了基于剩余时间的 RLC 重传和轮询指示。对于已经提交下层且尚未确认递送的 PDCP 数据，达到相应条件时，PDCP 可向下层发出指示。TS 38.322 V19.3.0 第 5.3.2 节规定 AM RLC 的重传处理，并针对同一 STATUS PDU 内同一 RLC SDU 的重复计数给出条件。第 5.3.3 节进一步定义 poll、POLL_SN 和 t-PollRetransmit 的关系。 [TS 38.323 V19.1.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.323/38323-j10.zip) · [TS 38.322 V19.3.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.322/38322-j30.zip)

## 会议决定与待处理提案

RAN2 #130 报告的 RLC-7 记载，自主重传应增加 RETX_COUNT。#135bis 的 R2-2606850 和 #136 的 R2-2608332 针对一次自主触发涉及同一 SDU 的多个分段，提议将计数增量合并为一次。#136 的 R2-2608843 也提议限制单次增量，并讨论重分段选择。这几项在本轮核对的官方 TDoc 清单中均登记为 postponed。 [RAN2 #130 报告](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_130/Report/R2-2505002.zip) · [R2-2606850](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_135bis/Docs/R2-2606850.zip) · [R2-2608332](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_136/Docs/R2-2608332.zip) · [R2-2608843](https://www.3gpp.org/ftp/tsg_ran/WG2_RL2/TSGR2_136/Docs/R2-2608843.zip)

[返回研究进展](#research-progress)
