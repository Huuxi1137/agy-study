# 个人学习工作区总导航

这里汇总了 `d:\gemini\` 下的 **4 个独立专题学习文件夹**（整理自 4 篇 X 精选长文/图解），以及你原有的 **`esp32-rpi-lab/`** 硬件基础实验室。每个文件夹都可以单独打开学习，也彼此互补。

---

## 一、专题总览

| 目录 | 主题 | 原文来源 | 定位与核心收获 |
| :--- | :--- | :--- | :--- |
| [`esp32-rpi-lab/`](./esp32-rpi-lab/README.md) | ESP32 & 树莓派零基础实验（已有） | 本地实测环境 | 已配好 **`ESP32-S3 N16R8`**（16MB Flash + 8MB PSRAM，`COM3` CH343）开发板环境 |
| [`study-01-first-principles/`](./study-01-first-principles/README.md) | 第一性原理思维 | `@BookNoteApp`（8 页图解，17 节） | 学会拆解假设、找真实目标、从事实重构最小可行方案 |
| [`study-02-esp32-ai-hardware/`](./study-02-esp32-ai-hardware/README.md) | 20 元 ESP32 AI 硬件与 AIoT | `@SIAxiom`（16 领域 300 项玩法） | 把大模型接进现实世界：`大模型 + MCP + ESP32 + 传感器 + 执行器` |
| [`study-03-gemini4-robotics/`](./study-03-gemini4-robotics/README.md) | Gemini 4 机器人工程实战 | `@Sprytixl`（完整指南 + Prompt 库） | 从桌面照片到 MuJoCo 3D 仿真、Build123d 参数化零件与 SO-101 真机迁移 |
| [`study-04-agentic-critical-thinking/`](./study-04-agentic-critical-thinking/README.md) | AI Agent 时代批判性思维 | `@addyosmani`（长文 + 17 篇延伸） | 防止认知投降与橡皮图章审阅，建立可落地的验证与校准习惯 |

---

## 二、专题联动关系

```mermaid
flowchart LR
    subgraph Mind["思维与协作底座"]
        S1["study-01-first-principles - 第一性原理拆解"]
        S4["study-04-agentic-critical-thinking - Agent 批判性思维与验收"]
    end

    subgraph Hardware["硬件与具身工程实战"]
        LAB["esp32-rpi-lab (已有) - ESP32-S3 N16R8 基础实验"]
        S2["study-02-esp32-ai-hardware - 20元 ESP32 + AI/MCP 实战"]
        S3["study-03-gemini4-robotics - Gemini 4 仿真到机械臂"]
    end

    S1 -->|"拆解 BOM 与真实目标"| S2
    S1 -->|"拆解机械与仿真假设"| S3
    LAB -->|"复用 S3-N16R8 开发板"| S2
    S2 -->|"传感器/执行器扩展"| S3
    S4 -->|"防认知投降 / 强制验收"| S2
    S4 -->|"防 /swarm 橡皮图章审阅"| S3
```

---

## 三、推荐学习节奏与总进度

你可以按个人兴趣任选一个文件夹独立开始，也可以按以下互补顺序推进：

- [ ] **第 1 步（打思维底座，30–60 分钟）**：读完 [`study-01-first-principles/`](./study-01-first-principles/README.md) 的核心原则，用一页纸工作表拆解一个你当前最想解决的问题。
- [ ] **第 2 步（立协作规矩，45 分钟）**：读完 [`study-04-agentic-critical-thinking/`](./study-04-agentic-critical-thinking/README.md)，把任务前 6 问和验证习惯用到后续所有 AI 辅助开发中。
- [ ] **第 3 步（点亮手头硬件，持续）**：在 [`esp32-rpi-lab/`](./esp32-rpi-lab/README.md) 跑通 Lab 01–04 后，进入 [`study-02-esp32-ai-hardware/`](./study-02-esp32-ai-hardware/README.md) 挑选一个 AIoT / 语音 / MCP 最小项目落地。
- [ ] **第 4 步（零硬件仿真入门，1 个周末）**：按照 [`study-03-gemini4-robotics/`](./study-03-gemini4-robotics/README.md) 的周六计划，先在纯 3D（MuJoCo + Build123d）里跑通第一个机器人分拣/抓取场景，再决定是否入手 SO-101 真机。

> **说明**：本索引及 4 个 `study-*` 文件夹均未改动 `esp32-rpi-lab/` 内的任何现有文件。
