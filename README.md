# 本科实验报告写作与审校

`academic-report-writing` 是一个用于中文实验报告和课程大作业的 Codex 技能。它根据任务书和实验记录组织正文，润色时保留关键数据、推理过程和必要的限定，终审时逐项核对教师要求。

## 快速使用

可以直接复制[通用提示词](prompts/universal-prompt.md)到对话中，再附上任务书、实验记录和需要修改的段落。

使用本地压缩包时，将解压得到的 academic-report-writing 文件夹放入项目的 .agents/skills/ 目录，确保 SKILL.md 位于该文件夹的第一层。重新打开会话后可以直接描述写作任务，或输入 `$academic-report-writing`。已经安装过的用户请先核对版本，避免同名副本干扰选择。

## 调用示例

- **撰写**　用 $academic-report-writing 根据任务书和测量表写结果分析。解释实测增益与理论值的差异，把尚需验证的原因单独列给我。
- **润色**　用 $academic-report-writing 只改第四章实验小结。保留关键计算，删去没有记录支持的猜测，说明本次实验解决了什么问题。
- **终审**　用 $academic-report-writing 对照评分要求审查全文。按页码列出问题和最小修改建议，先别改文件。

## 改写示例

> 原句：优化后效率大幅提高，证明该算法在任何情况下都有优势。
>
> 改写：在同一台机器上处理这组 10 万条记录时，五次运行的中位耗时从 84 ms 降至 51 ms。此次测试只覆盖这一种输入规模。

示例中的数据只用于演示。写自己的报告时，请提供实际测量记录。更多示例见[跨学科改写示例](references/bad-good-examples.md)。

## 写作与审校指南

[技能说明](SKILL.md) · [报告结构](references/report-structure.md) · [中文表达](references/writing-style.md) · [如何判断防御性表达](references/defensive-writing.md) · [终审方法](references/final-review.md)

## 如何决定分析深度

同样是实测增益低于理论值，若只要求比较，给出偏差就够了。若要解释差异，技能会结合负载、工作状态和测量条件检查原因。参数足够时估算影响量级，缺少记录时保留有依据的判断。

按问题查阅[跨学科分析方法](references/analysis-methods.md)、[误差分析](references/error-analysis.md)和[推理与结论](references/reasoning-and-conclusions.md)。独立提示词适合直接复制。技能版还能按需查阅完整指南。

## 长报告与审阅

复杂报告在允许写入时使用[项目记录](references/project-context.md)维护要求、数据出处和已确认的更正。普通句段润色和只读终审不建档。交稿前请将 .report-context 留在工作目录，不随成稿发送。

完整交付默认包含独立读者与原始材料核对。独立环境不可用时会说明实际检查范围。最终决定以材料为准，可以不改原文。例如只改一段时，可以核对引用它的图表，但不会顺手改写其他章节。

## 如何复核

查看[验收条件](evals/acceptance.md)、[短题评分](evals/rubric.md)和[本轮结果](evals/review.md)及[六道情境题实答](evals/context-results.md)。[上轮结果](evals/current.md)和[早期结果](evals/results.md)仅供追溯。通用提示词不自带文件权限或独立会话能力。

设计参考了 [Doc Coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) 的读者测试、[Humanizer](https://github.com/blader/humanizer) 的语义保护、[Scientific Writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing) 的证据区分和 [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) 的版本对照方法。
