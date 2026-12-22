# 开发板实测档案（`esptool` 自动探测）

以下参数于 2026-12-22 通过 `esptool v5.7.0` 从 `COM3` 实时读取：

| 项目 | 实测值 | 说明 |
| :--- | :--- | :--- |
| **串口号** | `COM3` | Windows 自动分配 |
| **USB 转串口芯片** | `USB-Enhanced-SERIAL CH343` (`VID_1A86&PID_55D3`) | WCH 沁恒，驱动已正常就绪 |
| **芯片型号** | **`ESP32-S3` (QFN56, revision v0.2)** | 高配主力型号（典型 N16R8 规格） |
| **CPU 与频率** | 双核 Xtensa LX7 + 低功耗协处理器（LP Core），**240 MHz** | 性能强劲，足够跑视觉/语音/Web 服务 |
| **无线能力** | **Wi-Fi (2.4 GHz)** + **Bluetooth 5 (LE)** | 可连路由器、做网页服务与蓝牙设备 |
| **晶振频率** | `40 MHz` | — |
| **Flash（闪存，存程序）** | **16 MB**（Quad SPI，3.3V，Manufacturer `68` / Device `4018`） | 容量很大，远超一般 4MB 入门板 |
| **PSRAM（外扩内存）** | **8 MB**（Embedded PSRAM `AP_3v3`） | 适合图像缓存、大数组和音频处理 |
| **MAC 地址** | `7c:4f:ad:1d:12:2c` | 全球唯一硬件地址 |
| **PlatformIO 配置** | `platform = espressif32@6.9.0` / `board = esp32-s3-devkitc-1` | 已适配 `16MB` Flash 与 UART0 串口 |

---

## 新手必须记住的 3 个引脚提示（ESP32-S3）

1. **串口输出走 `CH343`（UART0）**  
   因为你的 `COM3` 连在板载 `CH343` 转串口芯片上，所以 `platformio.ini` 里已显式设置 **`-DARDUINO_USB_CDC_ON_BOOT=0`**，保证 `Serial.println()` 稳定输出到 `COM3`。
2. **板载 WS2812 RGB 彩灯引脚**  
   ESP32-S3-DevKitC-1 官方板载一颗 **WS2812 可寻址 RGB 彩灯**：
   - v1.0 版本通常接在 **GPIO 48**（`esp32-s3-devkitc-1` 默认 `RGB_BUILTIN`）
   - v1.1 或部分国产 N16R8 兼容板通常接在 **GPIO 38**  
   如果 Lab 01 串口正常打印但彩灯没亮，只需把 `main.cpp` 的 LED 引脚改成 `38` 即可。
3. **接外设时的引脚避坑清单**
   - **放心用（推荐优先）**：GPIO `1`、`2`、`4`~`18`、`21`、`47`
   - **尽量避开（内部占用或影响启动）**：
     - GPIO `0`（BOOT 按键 / Strapping 启动模式引脚）
     - GPIO `3`、`45`、`46`（Strapping 引脚，接外部上下拉可能影响启动电压/模式）
     - GPIO `35`、`36`、`37`（**N16R8 的 8MB Octal PSRAM 占用！不要接外设**）
     - GPIO `43`、`44`（默认 UART0 TX/RX，连着 `CH343` 芯片，也就是你的 `COM3`）
     - GPIO `19`、`20`（芯片原生 USB D-/D+）
