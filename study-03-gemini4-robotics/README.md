# 专题 3：Gemini 4 机器人工程实战（From a Photo to a Real Robot）

> **来源**：Sprytix (`@Sprytixl`) — *Robotics Engineering with Gemini 4: From a Photo to a Real Robot (Full Guide)*  
> **发布时间**：2026-12-06  
> **原文链接**：https://x.com/Sprytixl/status/2129572226336804941

过去做机器人常常卡在实验室、高额预算和无数个“驱动报错/烧舵机”的夜晚。现在的核心工作流是：**拍一张桌面照片 → 在 MuJoCo 3D 仿真里免费撞毁和迭代 → 仿真 10/10 全通过 → 用同一套代码以 30% 慢速迁移到真机**。

---

## 一、目录导航

| 文件 | 内容 |
| :--- | :--- |
| [`01-gemini4-robotics-guide.md`](./01-gemini4-robotics-guide.md) | 原文 7 大章节完整精读（Gemini 4 四模型分工、四步闭环、`/swarm` 架构、7 个官方 Demo 汇总、Sim-to-Real 误差复盘） |
| [`02-prompts-and-swarm-playbook.md`](./02-prompts-and-swarm-playbook.md) | 原文全部 **5 组英文实战 Prompt**（含中文拆解注释与使用时机） |
| [`03-cad-as-code-starter/gripper_pad.py`](./03-cad-as-code-starter/gripper_pad.py) | `build123d` 参数化夹爪垫片起步脚本（改顶部变量即可重建 STL） |
| [`03-cad-as-code-starter/README.md`](./03-cad-as-code-starter/README.md) | `uv` 环境搭建 4 步法与 2cm 试打配合件 3D 打印技巧 |
| [`04-repos-and-sources.md`](./04-repos-and-sources.md) | 必看 **10 个 GitHub 仓库** + **7 篇一手出处链接**（按学习优先级排序） |

---

## 二、一个周末跑通第一个机器人（原文日程复刻）

不需要先买真机！周六纯 3D 仿真，周日有真机就上真机、没真机继续深化 3D。

### 周六（纯 3D 仿真，零硬件门槛）
- [ ] `09:00` 安装 Antigravity、Robotics 插件、`uv`、MuJoCo（见 [`03-cad-as-code-starter/README.md`](./03-cad-as-code-starter/README.md)）
- [ ] `10:00` 让 SO-101 机械臂在仿真里挥手：`"Bring up my SO-101 arm and make it wave" (sim only)`
- [ ] `11:00` 拍 3 张桌面照片，用 Prompt 构建 MuJoCo 桌面场景
- [ ] `13:00` **Vibe Sim**：用自然语言修正物体尺寸、加方块、加盒子
- [ ] `15:00` 第一次 `/swarm`：把一个方块抓进盒子里（目标 10/10 仿真通过）
- [ ] `17:00` 渲染最好的一次运行结果并复盘日志

### 周日（真机迁移，或继续 3D 进阶）
- [ ] `09:00` 用 `build123d` 脚本导出夹爪垫片，打印/订购（先打 2cm 配合试件）
- [ ] `11:00` 连接 SO-101 真机并完成标定（无真机则在 3D 中加障碍物/随机位置测试）
- [ ] `12:00` 以 **30% 最大速度**跑 5 次分拣，记录每一次失误与关节角度
- [ ] `14:00` 找出仿真与真机的 Top 3 差距，先修 3D 场景，再双端重跑
- [ ] `16:00` 录屏对比 3D 渲染与真机分屏效果

> **当前环境提示**：你当前工作区已挂载 `cad_cad` MCP（支持 `build123d` / Blender 等开源 CAD 工具）。如需使用文中同款 MuJoCo 机器人技能，可在 Antigravity Marketplace 安装官方 **Robotics Simulation (MuJoCo)** 插件。

---

## 三、真实预算与能力边界（务实预期）

### 真实预算（原文数据）
| 方案 | 费用组成 | 备注 |
| :--- | :--- | :--- |
| **纯 3D 仿真** | **`$0` 工具费**（MuJoCo、LeRobot、build123d 全部免费） | 另需 Google AI Pro 或 Ultra 订阅使用 Antigravity |
| **搭配 SO-101 真机** | 另加约 **`$100–$500`**（视供应商而定） | **不含** 3D 打印机、耗材、运费、税费 |

### 能做什么 vs. 不能做什么（`IT CAN` / `IT CAN'T`）

| 它能做到（IT CAN） | 它做不到（IT CAN'T） |
| :--- | :--- |
| 从照片、链接或纯文本构建物理仿真场景 | **速度远不如人类**：在 AA-Robotics 基准测试中，人类完成单个任务约 **20 秒**，AI 模型约需 **半小时** |
| 在你监督下连接并标定受支持的机械臂 | **不保证官方 Demo 用时**：原文 10 分钟 / 1 小时是 Google 自己的演示数据 |
| 上真机前在 3D 里编写并测试控制代码 | **Argon 并非人人可用**：需 Google AI Ultra 订阅 |
| 把可打印零件写成代码，改一个数字几秒出新模型 | **并非支持所有机械臂**：插件目前主要覆盖 **I2RT YAM**、**SO-101** 与 **Franka Research 3** |
| 协调多个 Agent 协作并汇报成功/失败项 | **不能独自保证安全**：**速度上限与物理急停键必须由人类掌握** |

> 原文提到的行业参考数据：报告显示美国机器人公司有 4,498 个在招工程岗位，中位年薪约 `` `$193,000` ``；自由职业者接 3D 场景或机器人 Demo 单（例如每周一单 `` `$500` ``）也能边学边验证商业价值。

---

## 四、与其他专题的联动

- 回到总导航：[`../LEARNING_INDEX.md`](../LEARNING_INDEX.md)
- 用第一性原理审视“是否现在就买真机”：[`../study-01-first-principles/03-practice-cases.md`](../study-01-first-principles/03-practice-cases.md)
- ESP32 低成本传感器/执行器扩展：[`../study-02-esp32-ai-hardware/README.md`](../study-02-esp32-ai-hardware/README.md)
- 防止在 `/swarm` 多 Agent 编排里陷入橡皮图章审阅：[`../study-04-agentic-critical-thinking/README.md`](../study-04-agentic-critical-thinking/README.md)
