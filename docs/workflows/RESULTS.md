# 结果判定与交付验收 / Results and delivery acceptance

[工作流 / Workflows](README.md) · [AI 契约 / AI contract](../ai/LLM_GUIDE.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

## Four different claims

| State | Required evidence | Does not establish |
| --- | --- | --- |
| Checked | Actual CIR/`.lis` validation outcome | A valid native physical model |
| Generated | Inspectable project, BBS or netlist plus records | Native solve completion or model accuracy |
| Executed | Native tool logs, completed jobs and actual data | Approved reference planes or specification compliance |
| Accepted | Reviewed inputs/model/mappings, approved criteria and complete results | Acceptance of another revision, toolchain or untested case |

A tool exit code or LLM statement alone cannot establish the final row. Keep the native status vocabulary and warnings; do not relabel missing evidence as PASS.

## Checklist by deliverable

1. **Native model and Touchstone:** verify source revisions, units, materials/layers, actual saved geometry, bump/solderball and physical port contact where relevant; confirm port count/order, reference impedance and solved frequency coverage. Reopen the saved native project when claiming saved-model correctness.
2. **Frequency-domain Signoff:** retain source data, port mapping, reference-plane approval and specification revision. Record each checked metric and threshold. Frequency-domain screening is not eye/BER/JEDEC certification. For DDR skew, check complete signal coverage, a common comparison frequency and the template formulas; missing signals remain UNVERIFIED.
3. **BBS:** check native conversion status, terminal identity/order, frequency range, fit-error criteria and comparison to source channels. A generated file or vendor post-completion warning is not an approved fit.
4. **HSPICE/ADS:** inspect models, reference pins, topology and native simulator execution. A netlist/case generator success is not a completed simulation. Each required lane/case must have its actual waveform/dataset.
5. **Eye and Mask:** verify rate/UI, clock/trigger, lane, time/voltage axes, Vref, measurement method, tool/template support, and the approved Mask geometry/standard revision. Inspect the rendered overlay and measured results. A picture without these bindings is illustrative, not Signoff. Unsupported Mask workflows remain unverified.
6. **Batch completeness:** compare requested versus successful/failed/unverified items. Keep job IDs, logs and manifests, input/template hashes and tool versions. A partial batch must not appear as an all-pass report.

## Acceptance record

Record the scope, input revisions, software/tool/license conditions, executed stages, artifact paths/hashes, measured values and limits, failures, unresolved evidence and reviewer. State the conclusion for that exact scope. Do not change a threshold, mapping or source merely to obtain PASS. The same rules apply whether a human or AI orchestrated the run.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 四种不同结论

| 状态 | 所需依据 | 不代表 |
| --- | --- | --- |
| 已检查 | CIR/`.lis` 的实际检查结果 | 原生物理模型有效 |
| 已生成 | 可检查的工程、BBS、网表及记录 | 原生求解完成或模型精确 |
| 已执行 | 原生工具日志、完成任务和真实数据 | 参考面获批或规范合格 |
| 已验收 | 输入/模型/映射审核、获批判据和完整结果 | 其他版本、工具链或未测场景也合格 |

工具退出码或 LLM 回复不能单独证明最终验收。保留原生状态和警告，不把缺少证据改写为 PASS。

## 按交付物检查

1. **原生模型与 Touchstone：** 核对输入版本、单位、材料/层叠、实际保存几何、适用的 bump/焊球与端口物理接触；确认端口数量/顺序、参考阻抗及已求解频段。声称保存模型正确时，需重新打开原生工程核验。
2. **频域 Signoff：** 保存源数据、端口映射、参考面批准和规范版本，逐项记录指标与阈值。频域筛查不是眼图、BER 或 JEDEC 认证。DDR skew 检查完整信号、共同比较频率和模板公式；缺失信号保持 UNVERIFIED。
3. **BBS：** 检查原生转换状态、端子身份/顺序、频段、拟合误差判据及与源信道的对照。文件生成或工具完成后警告不等于拟合获批。
4. **HSPICE/ADS：** 检查模型、参考引脚、拓扑及原生求解执行；网表/算例生成成功不等于仿真完成。每个必需 lane/case 都要有真实波形/数据集。
5. **眼图与 Mask：** 核对速率/UI、时钟/触发、lane、时间/电压坐标、Vref、测量方法、工具/模板支持及获批 Mask 几何/标准版本，检查实际叠加图和测量值。缺少上述绑定的图仅供示意，不作 Signoff。不支持的 Mask 流程保持未核验。
6. **批量完整性：** 对照请求项与成功/失败/未核验项，保留任务 ID、日志、清单、输入/模板摘要和工具版本。不能把部分成功呈现为全批通过。

## 验收记录

记录范围、输入版本、软件/工具/许可条件、实际执行阶段、产物路径/摘要、测量值和限值、失败、未核验依据及审核人，只对该明确范围下结论。不为得到 PASS 修改阈值、映射或源资料。人工与 AI 编排采用相同判据。

</details>
