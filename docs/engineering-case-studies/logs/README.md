# 实际运行日志与测量数据

<details name="readme-language">
<summary><strong>English</strong></summary>

## Execution evidence

The two progress excerpts retain actual resource, channel, Mode 0 and duration lines, with comments showing source line numbers and omitted sections. Summary files retain original STARTING/SUCCEEDED states and exit codes.

CSV completion and elapsed values are taken from the progress logs. Start timestamps are reconstructed by subtraction and inherit the completion timestamp's one-second precision. Measurements summarize these rows.

The shared runtime uses the phrase `Parallel PCB extraction` in both contexts. Identify the package batch through its `lpddr-pkg` summary and the technical report. Both batches are Mode 0.

[Case overview](../README.md) · [Measured results](../RUN_RESULTS.md)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

[案例首页](../README.md) · [运行结果](../RUN_RESULTS.md)

| 文件 | 内容 |
|---|---|
| `pkg-progress.excerpt.log` | 封装建模的资源、通道执行与结果原文节选 |
| `slt-pcb-progress.excerpt.log` | SLT PCB 建模的相同类别记录 |
| `pkg-summary.log` / `slt-pcb-summary.log` | 原始任务状态行 |
| `pkg-channel-times.csv` / `slt-pcb-channel-times.csv` | 完成时间、elapsed，以及由两者重建的起点 |
| `measurements.json` | 通道完成数量与 worker 耗时累计 |

节选保留原日志选中行，注释记录源行号与省略位置。含私有工程信息的其他行不在此目录。

CSV 中 `elapsed_seconds` 直接取自日志，`end` 为日志完成时间，`start = end - elapsed_seconds`。源日志的完成时间精确到秒，重建起点会受到该精度限制。

日志中的 `Parallel PCB extraction` 是运行时共用输出措辞，封装批次通过 `lpddr-pkg` 状态行和详细报告辨认。两批均记录 Mode 0，说明当批没有执行 HFSS 求解。

</details>
