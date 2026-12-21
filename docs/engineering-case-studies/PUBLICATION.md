# 材料与脱敏说明

<details name="readme-language">
<summary><strong>English</strong></summary>

## Sources and anonymization

The architecture image is rendered from slide 8 of the sanitized deck. Timeline plots use actual channel completion and elapsed fields. Eye images retain source pixels. The connector image illustrates structure and does not belong to the LPDDR measurement batches.

Progress excerpts contain selected source lines with original line numbers. Summary logs retain actual state transitions. CSV start times are reconstructed from completion time minus elapsed. Prompt templates are newly authored examples, not executed transcripts.

Original screenshots are restored with localized permanent pixel masks over project/company identifiers, private paths, credentials and machine identities; SLT is retained. The masked rasters replace the source media inside the deck, with no removable cover hiding an unmasked image. See the [engineering gallery](GALLERY.md). Original layouts, engineering databases, device models and entitlements are excluded. The current documentation task did not execute modeling, solving or physical acceptance.

[Case overview](README.md) · [Evidence and limits](RUN_RESULTS.md)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

[案例首页](README.md) · [运行结果](RUN_RESULTS.md)

本目录汇集个人自研项目 KetupaMK 的公开工程案例，展示实际过程、资源配置和交付结果。内容与任何雇主或客户的项目身份无关。

## 材料来源

| 材料 | 来源与处理 |
|---|---|
| 架构图 | 脱敏演示文稿第 8 页的渲染图，保留原有内容 |
| 执行时间线 | 按两批 progress.log 的完成时间及 elapsed 重建 |
| 写眼图、读叠加眼图 | 详细报告第 9 节的原始效果图，像素保持一致 |
| PCIe Slot 图 | 脱敏材料中的连接器内部结构，仅作结构展示 |
| 日志节选 | 从原始 progress.log 选取资源、端口数量、通道启动及完成、Mode 0 和总耗时的原文行 |
| 状态日志 | 原始 summary.log 的 STARTING、SUCCEEDED 与退出码 |
| 逐通道 CSV | 提取完成时间与 elapsed，任务起点按二者相减获得 |
| 参考提示词 | 依据案例步骤新整理的示例模板，没有在本次发布中执行 |
| 详细报告与演示文稿 | 使用已检查的公开脱敏副本，历史部署方式以当前版本文档为准 |

## 公开范围

正文中的项目编号、公司工程名称、私有路径及相关文件标识采用通用名称，保留 SLT。截图恢复原有建模、配置、执行与结果画面，仅对敏感文字进行不可逆的局部像素遮盖。演示文稿直接嵌入已遮盖图片，不以可移除的覆盖层隐藏原图。[查看工程图集](GALLERY.md)。图片及演示文稿的隐藏元数据已经清理。

原始版图、完整工程数据库、器件模型、私有网络与许可证文件不在本目录。这里的日志为选行节录，省略部分通过注释标出，未补写仿真输出。

## 数字的使用

两批 LPDDR 建模分别包含 20 个模型，共 40 个模型。两份报告的时域章节引用同一组 8 工况示例。手工时间与满并发服务器时间为估算，图示组织能力与批次执行记录各有自己的范围。

详细报告保留失败、告警、未求解和未核验状态。本次发布仅整理已有材料，没有启动建模、求解或重做物理验收。

</details>
