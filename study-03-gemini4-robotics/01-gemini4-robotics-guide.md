# Gemini 4 机器人工程完整精读指南

整理自 `@Sprytixl` — *Robotics Engineering with Gemini 4: From a Photo to a Real Robot (Full Guide)*（第 1–7 节）。

---

## 1. Gemini 4 家族在机器人实验室中的分工

Google 在几周内发布了 4 款 Gemini 4 模型，在机器人工程里各司其职：

| 模型 | 在你实验室中的角色 | 关键指标与价格（原文） |
| :--- | :--- | :--- |
| **Argon** | **物理大脑**：从视频/草图生成 3D 仿真与控制代码 | ERQA **87%**（前沿模型最高）；仅 Google AI Ultra 可在 Antigravity / AI Studio 使用 |
| **Hydrogen** | **眼睛与双手**：驱动机械臂、执行高频步骤 | Gemini Robotics ER 2 上 **84.8 vs 75.5**；`` `$1.50/$7.50` ``（每百万 tokens） |
| **Neon** | **实验室主管**：规划、拆解任务、审查每一步结果 | AA Coding Agent Index **#1**；`` `$3/$15` ``（每百万 tokens） |
| **Carbon** | **重型推理**：啃最难的设计问题 | 12 月 1 日起 `` `$4/$20` ``（每百万 tokens） |

### Argon 的两个代表性能力
- **看视频学投掷（Cornhole）**：只看一段视频就建立物理关系、自写仿真，教会 Apptronik 的 Apollo 人形机器人连中 **7 球**。
- **SO-101 自我迭代提速**：三轮训练将抓取放置时间从 **58.9 秒 → 22.9 秒 → 17.4 秒**；在另一项测试中，通过 **4,500+ 次**仿真练习，将现实世界成功率从 **56% 提升到 75%**。
- **实用选择**：Argon 门槛较高（Ultra 专享），但 Google 表示 **Hydrogen** 在日常抓取放置任务上表现接近 Argon 且成本更低，适合绝大多数个人开发者。

---

## 2. 从一张照片到 3D 世界（四步闭环）

每一个好机器人都被建造两次：**先在 3D 里建一次（免费撞坏、免费重来），再到现实世界里跑一次。**

```mermaid
flowchart LR
    S1["STEP 1: 拍桌面照片 - 3 张照片 / 链接 / 文字"] --> S2["STEP 2: MuJoCo 3D 世界 - Robotics 插件建模 + Vibe Sim"]
    S2 --> S3["STEP 3: 仿真反复练 - Agent 测试直到 10/10 全通过"]
    S3 --> S4["STEP 4: 真机慢速验证 - 同套代码 30% 速度, 记录每次失误"]
```

### MuJoCo：让机器人“训练”的物理世界
- Antigravity 的 **Robotics 插件**内置了 **7 个 MuJoCo 技能**。
- 上传桌面照片、链接或文本描述，Agent 会搭建包含机械臂、桌面和物体的物理场景。
- **Vibe Sim**：像和人聊天一样修改形状、位置和重量（例如：“方块太靠右了，往机械臂挪近 5 cm；盒子加高 2 cm、加重到 300 g”）。

### Blender：让人“看”的 3D 世界（数字孪生与渲染）
- **MuJoCo 管物理，Blender 管颜值**（产品渲染、演示视频、车间数字孪生）。
- 开发者通过 `blender-mcp` 把 Neon 接到 Blender：让 Agent 写脚本 → 渲染预览图 → 自己看图找错 → 修复。
- **Christos Antonopoulos 案例**：约 4 小时让 Neon 写出全部脚本，搭建含 **104 个物体**的东京后街场景。
- **关键避坑（render-and-check 铁律）**：**必须让 Agent 看见自己的渲染图！** 没有“渲染-对比-修正”闭环，Agent 就是在盲摆物体，超过 20 个物体后场景就会崩坏。

---

## 3. 官方与社区已落地的 Demo 汇总（“Vibe Robotics”）

| Demo | 模型 / 工具 | 耗时 / 成果 |
| :--- | :--- | :--- |
| **I2RT YAM 机械臂 Bring-up** | Hydrogen + 插件 | 约 **10 分钟**，USB 插入到标定并动起来 |
| **传送带零食分拣器** | Hydrogen + MuJoCo | 约 **1 小时**，白板草图到真机运行 |
| **双臂肥皂店打包** | Hydrogen + 插件 | 双臂打包订单并打印小票/便签 |
| **Franka FR3 Duo 下国际象棋** | Hydrogen + 插件 | 自己对弈或与人类对弈 |
| **Apollo 人形机器人扔沙包** | Argon | 看单段视频学习，连中 **7 次** |
| **SO-101 抓取放置提速** | Argon | **58.9s → 22.9s → 17.4s**（三轮） |
| **东京后街 104 物体场景** | Neon + Blender MCP | 约 **4 小时**完成 |

> 所有 Demo 背后都是**同一个铁律**：机器人先在 3D 副本里练通，只有通过仿真验收的版本，才允许接触真实硬件。

---

## 4. 用代码设计机器人零件（CAD as Code）

3D 世界只是前半截，后半截是**机器人自己的零件**（夹爪手指、相机支架、传感器底座）。

- 用 Python 库 **`build123d`** 把零件写成带顶部参数变量的脚本——把 `40` 改成 `50`，1 秒得到加长版夹爪垫片（见 [`03-cad-as-code-starter/gripper_pad.py`](./03-cad-as-code-starter/gripper_pad.py)）。
- 3D 打印结构规则：**最小壁厚 2.5 mm、所有配合预留 0.2 mm 间隙、悬垂不超过 45°、平底朝下便于打印**。
- **没人告诉你的省时技巧**：先打一个 **2 cm 的局部配合试件**（10 分钟），确认公差合适再打完整件（3 小时）。

---

## 5. `/swarm` 多 Agent 机器人实验室架构

> 核心安全红线：**速度限制与物理急停键永远只归人类掌控（Humans only）！**

```mermaid
flowchart TB
    YOU["YOU - 人类总控 / 速度上限 / 急停键"] --> NEON["GEMINI 4 NEON - coordinator + verifier (规划 / 分工 / 验收)"]
    NEON --> B3D["HYDROGEN - 3D builder (MuJoCo 桌面场景)"]
    NEON --> CTRL["HYDROGEN - Controller (抓取 / 放置 / 归位, max 30% 速)"]
    NEON --> PERC["HYDROGEN - Perception (识别物体与抓取点)"]
    NEON --> PART["NEON - Part designer (build123d 新夹爪垫片)"]
    B3D --> GATE["MuJoCo 10/10 passes -> real arm at 30% speed (5 slow runs)"]
    CTRL --> GATE
    PERC --> GATE
    PART --> GATE
```

### 真正的课程在 **Sim-to-Real 的差距里**
真机跑 5 次慢速测试时，记下每次失误和关节角，让验证者（Verifier）对比仿真列出 **Top 3 差距原因**——常见原因包括：
- 摩擦力与仿真设定不同
- 线缆在移动时拽住了手腕
- 真实摄像头位置比仿真偏移了 2 cm

**修正流程**：先修 3D 场景让仿真更贴近现实 → 重新验证 → 再跑真机。每次迭代都会让下一轮更接近现实。

---

## 6. 延伸阅读与代码入口

- 所有英文实战 Prompt 原文：[`02-prompts-and-swarm-playbook.md`](./02-prompts-and-swarm-playbook.md)
- 全部 10 个开源仓库与 7 篇一手出处：[`04-repos-and-sources.md`](./04-repos-and-sources.md)
