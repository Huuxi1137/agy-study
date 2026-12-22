# ESP32 & 树莓派 零基础学习与设计实验室

欢迎来到你的嵌入式学习工作区！这里按 **“边看笔记 → 边改代码 → 烧录真机 → 看串口日志”** 的节奏设计，零基础也能快速拿到正反馈。

---

## 一、VS Code + PlatformIO 常用按钮速查

打开 `esp32-learning.code-workspace` 后，看 VS Code **最底部蓝色状态栏**（或左侧小蚂蚁图标）：

| 图标 / 按钮 | 名称 | 作用 |
| :--- | :--- | :--- |
| `✓` | **Build（编译）** | 把你写的 C/C++ 代码翻译成 ESP32 能执行的机器码，检查语法错误 |
| `→` | **Upload（上传/烧录）** | 把编译好的程序通过 `COM3` 写入 ESP32 的 Flash 芯片（会自动先编译） |
| `🔌` | **Serial Monitor（串口监视器）** | 打开与 ESP32 的实时“文字聊天窗”，查看 `Serial.println()` 打印的日志 |
| `🗑️` | **Clean（清理）** | 删除临时编译缓存（遇到莫名其妙的编译错误时点它） |

> **小贴士**：烧录前如果之前开着串口监视器，先点终端里的 `Ctrl+C` 或关闭监视器面板，避免 `COM3` 端口被占用（PlatformIO 也会尽量自动释放）。

---

## 二、分阶段学习路线与进度表

### 阶段 0：认识开发板与跑通工具链
- [x] 安装 VS Code + PlatformIO + C/C++ + 中文语言包
- [x] 识别 `COM3`（CH343）开发板芯片型号与 Flash 参数（见 [02-board-profile.md](00-notes/02-board-profile.md)）
- [x] 阅读第一课：[硬件安全与基础原理](00-notes/01-hardware-safety-and-basics.md)
- [ ] 跑通并理解 **Lab 01**（串口心跳 + 板载灯闪烁）

### 阶段 1：ESP32 基础外设（裸板即可完成）
- [ ] **Lab 01**：Hello ESP32 —— 串口打印芯片信息 + 板载灯闪烁
- [ ] **Lab 02**：串口双向交互 —— 在电脑键盘发命令控制灯开关、读取按键状态
- [ ] **Lab 03**：PWM 呼吸灯 —— 理解占空比与平滑渐变控制

### 阶段 2：ESP32 联网与物联网
- [ ] **Lab 04**：Wi-Fi 扫描与网页控灯 —— 用手机浏览器控制 ESP32
- [ ] **Lab 05**：外接传感器与协议 —— 面包板接线、I2C / ADC / MQTT（需备外设）

### 阶段 3：树莓派 Linux 与上位机
- [ ] 详见 [03-raspberry-pi/README.md](03-raspberry-pi/README.md)

### 阶段 4：双板联动与硬件设计（PCB / 3D 外壳）
- [ ] 详见 [04-hardware-design/README.md](04-hardware-design/README.md) 与 [05-projects/README.md](05-projects/README.md)

---

## 三、目录导航

```text
esp32-rpi-lab/
├── esp32-learning.code-workspace   # 双击或用 VS Code 打开这个工作区文件
├── README.md                       # 本文件：总路线与进度勾选
├── 00-notes/                       # 零基础讲义、开发板实测档案、踩坑速查
├── 01-electronics/                 # 电路基础与元器件笔记
├── 02-esp32/                       # ESP32 实验（含 Lab 01）
├── 03-raspberry-pi/                # 树莓派学习预留区
├── 04-hardware-design/             # 原理图 / PCB / 3D 外壳设计预留区
├── 05-projects/                    # ESP32 + 树莓派联动实战项目预留区
└── scripts/
    └── monitor.py                  # 轻量命令行串口监视器脚本
```
