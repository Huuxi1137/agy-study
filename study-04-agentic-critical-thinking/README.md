# 专题 4：AI Agent 时代的批判性思维（Critical Thinking When Agents Do the Work）

> **来源**：Addy Osmani (`@addyosmani`, Claude Code @ Anthropic) — *Critical thinking when agents do the work*  
> **发布时间**：2026-11-03（14 分钟阅读）  
> **原文链接**：https://x.com/addyosmani/status/2117512471930167377

当绝大多数工作流都交给 AI Agent 并行推进时，**默认没有任何机制会逼你保持批判性思维**。模型越强、答案越顺眼、明显低级错误越少，人就越容易悄悄放松警惕——你必须在日常流程里**主动把思考与验证设计进去**。

> 本文不是劝你少用 Agent，而是教你如何在高强度使用 Agent 的同时，**守住判断力、验证力和最终责任感**。

---

## 一、目录导航

| 文件 | 内容 |
| :--- | :--- |
| [`01-article-deep-dive.md`](./01-article-deep-dive.md) | 全文结构化精读（认知退化光谱图、6 大核心概念词典、四大防退化支柱、8 条随身准则） |
| [`02-daily-checklists-and-prompts.md`](./02-daily-checklists-and-prompts.md) | 任务前 6 问清单 + 任务后验收清单 + **5 个可直接复制的抗退化 Prompt 模板** |
| [`03-calibration-log-template.md`](./03-calibration-log-template.md) | 每周“无 AI 手做校准”日志 + 每月技能盘点表 + 原文全部 **17 篇延伸阅读链接** |

---

## 二、分阶段学习与落地路线

### 阶段 1：看清隐形陷阱（精读）
- [ ] 阅读 [`01-article-deep-dive.md`](./01-article-deep-dive.md)，判断自己最近在哪些任务上滑向了 **Deferral（推诿）** 甚至 **Surrender（认知投降）**
- [ ] 弄懂 6 个核心术语：`Cognitive Surrender`、`Cognitive Debt`、`Comprehension Debt`、`Intent Debt`、`Orchestration Tax`、`Paradox of Supervision`

### 阶段 2：把批判性思维塞进工作流（立规矩）
- [ ] 从 [`02-daily-checklists-and-prompts.md`](./02-daily-checklists-and-prompts.md) 挑出 **2 个习惯**，立刻用到接下来 3 次 AI 协作里：
  - 提问前先写下自己的 1 句话假设
  - 收到完成通知时，**先看实际执行的命令与输出，再看总结**
  - 收尾固定追问一句：`"Did I miss anything?"`
- [ ] 在做 [`../study-02-esp32-ai-hardware/`](../study-02-esp32-ai-hardware/README.md) 接线或 [`../study-03-gemini4-robotics/`](../study-03-gemini4-robotics/README.md) `/swarm` 编排时，对每项“绿灯通过”追问：**它证明了什么？没证明什么？**

### 阶段 3：长期校准（防技能退化）
- [ ] 复制 [`03-calibration-log-template.md`](./03-calibration-log-template.md)，安排本周第 1 次 **“无 AI 校准练习”**（例如不让 AI 代劳，亲手写一段 ESP32 小函数或手绘一页模块接线）
- [ ] 月底做一次技能盘点，回答那个问题：**“如果没有 AI，我会迷失到什么程度？”**

---

## 三、与其他专题的联动

- 回到总导航：[`../LEARNING_INDEX.md`](../LEARNING_INDEX.md)
- 与第一性原理互补（一个拆解问题本质，一个审视 AI 代理结果）：[`../study-01-first-principles/README.md`](../study-01-first-principles/README.md)
- 用于 ESP32 硬件开发防盲目照抄代码与接线：[`../study-02-esp32-ai-hardware/README.md`](../study-02-esp32-ai-hardware/README.md)
- 用于 Gemini 4 `/swarm` 多 Agent 机器人验收：[`../study-03-gemini4-robotics/README.md`](../study-03-gemini4-robotics/README.md)
