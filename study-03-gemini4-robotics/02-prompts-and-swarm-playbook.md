# Gemini 4 机器人工程实战 Prompt 手册（原文完整保留）

完整保留 `@Sprytixl` 原文中的全部 **5 组英文 Prompt**，并配中文拆解说明，方便你直接复制修改使用。

---

## Prompt 1：桌面照片 → MuJoCo 3D 场景 + Vibe Sim 迭代修正

**使用时机**：周六上午，先把你的桌面拍 3 张照片放进 `/sim/photos`。

### 1A. 初次建景
```text
Build a MuJoCo scene of my desk from the 3 photos in /sim/photos.
Include: my SO-101 arm at the left edge, a red 3 cm cube,
a small box and a laptop as an obstacle.
Use real sizes from the photos, mark anything you had to guess.
Render a top view and a side view so I can check it.
```

### 1B. 自然语言微调（Vibe Sim）
```text
The cube is too far right, move it 5 cm closer to the arm.
Make the box 2 cm taller and heavier, 300 g.
Add a second cube, blue, next to the first one.
Render again.
```

**中文拆解要点**：
- 明确要求 `mark anything you had to guess`（标出猜测的尺寸），方便你第一时间纠错。
- 必须要求渲染 `top view` 和 `side view`（俯视图 + 侧视图），靠人眼核查比例与碰撞风险。

---

## Prompt 2：Blender MCP 工作台场景（带渲染自检闭环）

**使用时机**：需要做演示视频、数字孪生渲染图，或者需要把场景做得逼真好看时。

```text
Using the Blender MCP, build a 3D scene of a small robotics
workbench: an SO-101 arm, a 3D printer, a laptop and cable clutter.
After every 10 objects, render a preview, compare it with the
reference photo in /refs and list what looks wrong before fixing.
Save a new .blend version after every fix.
```

**中文拆解要点**：
- 核心是那句 **`After every 10 objects, render a preview...`**——强制 Agent 每摆 10 个物体就看一次图、对比参考照、先列问题再改，并且每次保存新版本 `.blend` 防止改坏回不去。

---

## Prompt 3：Build123d 参数化零件（SO-101 相机支架）

**使用时机**：需要给机械臂自制夹爪、相机支架、传感器底座时。

```text
Write a build123d script for a camera mount for my SO-101 arm.
The camera is 32 x 32 mm with M2 holes 28 mm apart.
The mount clips onto the wrist link (read its STL in /cad/so101).
Rules: 2.5 mm minimum wall, 0.2 mm clearance on every fit,
no overhang steeper than 45 degrees, flat side down for printing.
Put every size as a variable at the top with a comment.
Export STL and render 3 views so I can check it before printing.
```

**中文拆解要点**：
- 把可打印工艺约束直接写死进 Prompt：**最小壁厚 2.5 mm、配合间隙 0.2 mm、最大悬垂角 45°、平底朝下**。
- 要求 **所有尺寸都放在文件顶部做带注释的变量**，并先输出 3 视图人工检查，再做 **2 cm 局部试打件**验证配合松紧。

---

## Prompt 4：`/swarm` 四角色机器人实验室编排

**使用时机**：仿真环境建好后，发起完整的分拣任务多 Agent 协作。

```text
/swarm Make my SO-101 sort red and blue cubes into two boxes.

Team:
- 3D builder: MuJoCo scene of my desk from /sim/photos.
- Perception: find each cube in the camera image, return its
  position in the arm's base frame.
- Controller: grasp, place, return home. Max speed 30%.
- Part designer: if the gripper slips, design a new pad in
  build123d and tell me what to print.
- Workers on Gemini 4 Hydrogen, verifier on Neon.

Done means:
- 10 out of 10 sorts pass in MuJoCo with random cube positions.
- A render of the best run is saved in /logs.
- Verifier report: what passed, what failed, what I must check
  before the real arm.
```

**中文拆解要点**：
- 把“完成标准（Done means）”写成**可核查的硬证据**：随机位置 10/10 通过、保存最佳运行渲染到 `/logs`、输出验收报告。
- 用 **Hydrogen** 当执行工降成本，用 **Neon** 当验收者守质量。
- 协作期间配合 [`../study-04-agentic-critical-thinking/02-daily-checklists-and-prompts.md`](../study-04-agentic-critical-thinking/02-daily-checklists-and-prompts.md) 检查“10/10 绿灯到底测了什么、没测什么”。

---

## Prompt 5：真机 30% 慢速验证与 Sim-to-Real 误差复盘

**使用时机**：仿真 10/10 通过、准备上真机 SO-101 时。

```text
The sort passed in MuJoCo. Bring up the real SO-101, confirm
calibration, then run 5 slow attempts. Log every miss with the
joint angles. Compare with the sim and list the top 3 reasons for
any difference. Stop after any collision and wait for me.
```

**中文拆解要点**：
- 绝不允许跳过标定或直接全速跑；先跑 **5 次慢速（≤30%）** 并强制要求“**发生任何碰撞立刻停机等我**”。
- 把真机失误和关节角日志喂回仿真，定位 Top 3 差距来源，然后先修正 3D 场景。
