# 必看开源仓库（10 个）与一手出处（7 篇）

完整整理自 `@Sprytixl` 原文 *Robotics Engineering with Gemini 4: From a Photo to a Real Robot (Full Guide)*。

---

## 一、10 个核心 GitHub 仓库（按学习优先级分组）

### P0：先跑通 3D 仿真与插件
| 仓库 | 链接 | 用途 |
| :--- | :--- | :--- |
| **`robotics-antigravity-plugin`** | https://github.com/google-deepmind/robotics-antigravity-plugin | Google 官方 Antigravity 机器人插件（bring-up、7 个 MuJoCo 技能、控制） |
| **`mujoco`** | https://github.com/google-deepmind/mujoco | 机器人训练与仿真所用的物理引擎 |
| **`mujoco_menagerie`** | https://github.com/google-deepmind/mujoco_menagerie | 现成的高质量真实机器人 3D 模型库 |

### P1：SO-101 硬件生态与策略训练
| 仓库 / 文档 | 链接 | 用途 |
| :--- | :--- | :--- |
| **`lerobot`** | https://github.com/huggingface/lerobot | 采集数据并训练机器人策略（Hugging Face） |
| **`SO-ARM100`** | https://github.com/TheRobotStudio/SO-ARM100 | 可 3D 打印的 SO-100 / SO-101 机械臂开源图纸与装配文件 |
| **SO-101 官方组装文档** | https://huggingface.co/docs/lerobot/so101 | Hugging Face LeRobot SO-101 组装与标定指南 |

### P2：CAD 代码化、渲染与能力基准
| 仓库 | 链接 | 用途 |
| :--- | :--- | :--- |
| **`build123d`** | https://github.com/gumyr/build123d | 用 Python 代码做参数化 CAD（原文推荐首选） |
| **`cadquery`** | https://github.com/CadQuery/cadquery | 另一套成熟的代码优先 CAD 库 |
| **`blender-mcp`** | https://github.com/ahujasid/blender-mcp | 把 AI Agent 连接到 Blender 做建模与渲染闭环 |
| **`gemini-skills`** | https://github.com/google-gemini/gemini-skills | Gemini API 官方技能库 |
| **`ERQA`** | https://github.com/embodiedreasoning/ERQA | 衡量 3D 具身空间推理的评测基准（Argon 87% 的出处） |

---

## 二、7 篇一手出处与参考报道

1. **Gemini 4 Argon for Robotics** — Google Developers Blog（2026-10-13）：https://developers.googleblog.com/gemini-4-argon-for-robotics/
2. **Gemini 4 Hydrogen for robotics** — Google Developers Blog（2026-11-17）：https://developers.googleblog.com/gemini-hydrogen-for-robotics/
3. **Robotics plugin and Hydrogen** — Humanoids Daily：https://www.humanoidsdaily.com/news/gemini-4-hydrogen-robotics-antigravity-plugin
4. **Neon + Cloud Blender, 104-object scene** — v2fun.ai：https://v2fun.ai/blog/gemini-4-neon-cloud-blender-constructing-detailed-104-object-scene
5. **Introducing Gemini 4 Neon** — Google Blog：https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
6. **AA-Robotics eight-task benchmark** — Magica：https://magica.com/news/artificial-analysis-aa-robotics-eight-task-benchmark
7. **SO-101 launch** — TechCrunch（2025-04-28）：https://techcrunch.com/2025/04/28/hugging-face-releases-a-3d-printed-robotic-arm-starting-at-100

### 附加参考（原文正文内引用）
- Apollo Technical 机器人工程岗位报告：https://www.apollotechnical.com/robotics-engineering-report/
