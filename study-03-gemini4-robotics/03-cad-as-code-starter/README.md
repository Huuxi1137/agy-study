# `build123d` 参数化零件起步环境（CAD as Code）

本目录存放原文 Section 4 的参数化夹爪垫片示例脚本 [`gripper_pad.py`](./gripper_pad.py)，演示“**把零件写成带顶部命名变量的 Python 代码，改一个数字 1 秒重出 STL**”。

---

## 一、原文 4 步搭建机器人开发实验室

```text
1. 打开 Antigravity（Google AI Pro 或 Ultra）→ Customizations → Build With Google → 安装 "Robotics" 插件
2. uv init robot-lab && cd robot-lab
3. uv add mujoco lerobot build123d
4. 模型分工：Gemini 4 Neon 负责 /swarm 协调与验收，Hydrogen 负责 Workers
```

---

## 二、运行示例脚本

在安装好 `build123d` 的 `uv` 环境中运行：

```powershell
uv run python gripper_pad.py
```

脚本会在同目录生成 `gripper_pad.stl`（默认 `40 × 18 × 4 mm`，在 `x = 15 mm` 处开一个 `r = 1.6 mm` 的 M3 螺丝通孔）。

**参数化体验**：打开 [`gripper_pad.py`](./gripper_pad.py)，把 `PAD_LENGTH_MM = 40.0` 改为 `50.0`，重新运行即可得到加长版垫片。

---

## 三、3D 打印防翻车小技巧（原文提醒）

> **The part nobody tells you**：打完整零件之前，先切片截取关键配合部位打一个 **2 cm 小测试件**。
> - 试打件成本：**约 10 分钟**
> - 完整件尺寸差 0.2 mm 装配不上：**白费 3 小时**

设计任何与机械臂腕部/电机配合的支架时，记得把以下约束写进代码或 Prompt：
- 最小壁厚：`>= 2.5 mm`
- 装配间隙：`0.2 mm`（根据自己打印机实测微调）
- 悬垂角：`<= 45°`
- 摆放朝向：最大平面贴热床（flat side down）
