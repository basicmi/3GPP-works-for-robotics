# 3GPP 资料研究

从仓库根目录运行。需要 Python 3.12，提取 PDF 需要系统提供 `pdftotext`，提取旧版 DOC 需要 `antiword`。

```sh
python3 research/run.py \
  --question 'DSR 规定了什么？RAN1 会议原件如何描述其议题？' \
  --term 'Delay Status Report MAC CE' \
  --term 'General aspects and frameworks' \
  --directory 'https://www.3gpp.org/ftp/tsg_ran/wg1_rl1/TSGR1_124/Docs/' 'R1-2601573.zip' \
  --source 'https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/18.08.00_60/ts_138321v180800p.pdf' \
  --output /workspace/scratch/3gpp-example
```

`--directory` 接收官方归档目录和文件名筛选词，`--source` 接收已知的原件链接，两者都可重复指定。`--term` 搜索正文中的字面短语，`--question` 记录研究目标。工具默认最多采集 10 份文件。筛选范围过大时返回错误，可缩小文件名范围再运行。

选择仓库外尚不存在的输出目录。每个来源保存原件、提取文本及带 SHA-256 的采集记录。根目录的 `evidence.json` 记录命中片段、提取文本行号和 PDF 文件页序号，并列出检索或提取失败。命中为零或存在采集错误时返回非零状态，已采集的结果仍可查看。

按 [证据核验规则](../docs/research/evidence-method.md) 回查原件的版本、条款、表格和适用条件，再判断片段是否支持研究问题。PDF 文件页序号可能与版面页码不同。报告中的命中均标为待复核。会议贡献、会议总结及正式规范各有其证据用途。

## 在 Agent 中运行

为 Agent 任务选择能检出本仓库和此功能所在分支的执行环境。进入任务实际检出的仓库根目录，运行 `python3 research/run.py --help` 确认命令可用。云任务的工作区路径由所选环境决定。

受限网络环境可将 `www.3gpp.org`、`ftp.3gpp.org`、`portal.3gpp.org` 和 `www.etsi.org` 加入 HTTPS 出站允许列表。保留平台提供的代理及 CA 配置。用以下命令验证当前任务能读取官方目录，再运行上面的端到端示例。

```sh
python3 research/collect_sources.py search \
  'https://www.3gpp.org/ftp/Specs/archive/38_series/38.321/' '38321-i80.zip'
```

执行环境配置和代码版本需要各自可用。任务中出现 DNS 解析错误时，先检查任务是否运行在预期的环境，以及该环境是否配置了出站代理和允许的域名。
