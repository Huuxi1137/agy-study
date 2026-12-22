# 日常检查清单与抗退化 Prompt 模板

把 Addy Osmani 的原则变成不需要意志力就能执行的**肌肉记忆与复制即用模板**。

---

## 一、任务前 6 问清单（提问 / 启动 Agent 前）

- [ ] **1. 我有自己的假设了吗？**（*Did I formulate a hypothesis before asking?*）  
  先在脑子里或纸上写下 1 句猜测（猜错没关系，防止被 AI 写得太顺的答案锚定住）。
- [ ] **2. 我是在让它帮我想，还是替我想？**（*Help me think vs. offload thinking?*）  
  两种都行，只要我此刻心里清楚是哪一种。
- [ ] **3. 什么情况能证明这个方案是错的？**（*What would have to be true for this to be wrong?*）  
  模型的“自信程度”远不如一个真实可跑的测试。
- [ ] **4. 我听过反方角度了吗？**（*Have I heard the counter argument?*）  
  重要且开放的决定，让另一个模型/新会话站在对立面反驳一次。
- [ ] **5. 我敢在维护者面前为此押注吗？**（*Would I bet on this in front of the person who has to maintain it?*）  
  这是决定“能否交付”的最低问责线。
- [ ] **6. 我正在放弃练习什么技能？**（*What am I no longer practicing?*）  
  如果是刻意放弃的常规杂活 OK；如果是核心能力，要标记出来。

> **前端 Brief 四要素**：写复杂任务时，先用自己的话补全：**受众 / 目标、明确不做的事（Out-of-scope）、已知约束、可核查的完成定义（Verified = ?）**。

---

## 二、任务后验收清单（收到 Agent 完成通知时）

- [ ] **先看证据，后看总结**：先看实际跑了什么命令、改了哪些文件、原始日志/截图返回了什么，最后才读文字汇总。
- [ ] **绿灯双问**：针对每一项“测试通过 / 构建成功”，写下：
  - 它**证明了**什么？
  - 它**没有证明**什么？
- [ ] **查隐含决定**：它是否悄悄改了默认值、跳过某条边界、或者在冲突需求里替我做了取舍？
- [ ] **非代码任务抽查**：若是调研/总结/数据分析，至少核查 2 处原始文档，并自己重算 1 个关键数字。
- [ ] **说不清不合并**：抽查几行代码或关键结论，如果连着 Agent 都讲不明白，暂缓提交。

---

## 三、5 个可直接复制的抗退化 Prompt 模板

### 1. 盲区扫描（Blind Spot Pass）
**适用场景**：刚开始一个陌生领域（例如刚接触某个 ESP32 外设或新仿真库），还不知道该问什么时。
```text
Here is what I currently know and plan to do:
[贴上你的想法、已知事实和假设]

Run a blind spot pass on this:
1. List the unknown unknowns I probably haven't thought about yet.
2. Flag which of my statements are untested assumptions vs. solid facts.
3. Tell me the top 3 failure modes that would break this plan early.
Do not jump to writing the final solution yet.
```

### 2. 反方论证（Counter-Argument）
**适用场景**：重大技术选型、架构取舍、或你已经对某个方案很上头时（建议在新会话中运行）。
```text
I am leaning toward this decision: [写下你的倾向与理由].

Play devil's advocate and make the strongest possible argument AGAINST it.
Focus on: hidden maintenance costs, edge cases, simpler alternatives,
and what would have to be true for me to regret this choice in 3 months.
```

### 3. 隐含决策与假设审计（Decisions & Assumptions Audit）
**适用场景**：长会话完成一大批改动后，防止被“一切正常”的总结掩盖细节。
```text
Before summarizing success, list every decision and assumption you made
without my explicit instruction in this session:
- Defaults you chose
- Scope items you deferred or dropped
- Ambiguities or conflicting requirements you interpreted on your own
- Edge cases your verification checks did NOT cover
```

### 4. 合并前过关小测（Quiz-Before-Merge）
**适用场景**：审阅 AI 生成的大段代码/方案文档，落实“满分通过才合并”。
```text
Write a concise report of the changes you made (including why each key
decision was taken), then add a 5-question quiz at the bottom testing
whether I actually understand the tricky parts, edge cases, and failure
modes. Do not show the answers until I respond.
```

### 5. 收尾补漏必问（Final Sanity Check）
**适用场景**：几乎每一次复杂任务结束时（原文实测经常再挖出 2–3 个问题）。
```text
Did I miss anything? Look with fresh eyes for subtle bugs, untested paths,
contradictions, or anything I should manually double-check before signing off.
```
