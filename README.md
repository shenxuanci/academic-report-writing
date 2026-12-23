# 本科实验报告写作与审校

`academic-report-writing` 是一个用于中文实验报告和课程大作业的 Codex 技能。它根据任务书和实验记录组织正文，润色时保留关键数据、推理过程和必要的限定，终审时逐项核对教师要求。

## 快速使用

可以直接复制[通用提示词](prompts/universal-prompt.md)到对话中，再附上任务书、实验记录和需要修改的段落。

如果使用 Codex，可在项目根目录运行以下命令安装到当前项目。重新打开 Codex 会话后，输入 `$academic-report-writing` 调用。

```sh
git clone https://github.com/shenxuanci/academic-report-writing.git .agents/skills/academic-report-writing
```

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

[测试案例](evals/cases.json) · [评测方法](evals/rubric.md) · [回归记录](evals/results.md)
