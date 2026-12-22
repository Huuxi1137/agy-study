// ============================================================
// Lab 01: Hello ESP32-S3 —— 串口心跳 + 板载 RGB 彩灯闪烁
//
// 零基础只需要先记住 2 个函数：
//   1. setup()：板子通电或按 RST 键后，只执行一次
//   2. loop() ：setup() 执行完后，无限循环反复执行
// ============================================================

#include <Arduino.h>

// 记录一共跳动了多少次（uint32_t 表示非负整数）
static uint32_t tickCount = 0;

// 记录灯当前的开关状态（true = 亮，false = 灭）
static bool ledState = false;

// 闪烁间隔（单位：毫秒，1000 毫秒 = 1 秒）
// 练手挑战：试着把 1000 改成 200，再点一次 Upload 看看变化！
static const uint32_t BLINK_INTERVAL_MS = 200;

void setup() {
  // 打开串口通信，波特率 115200（必须和 platformio.ini 的 monitor_speed 一致）
  Serial.begin(115200);
  delay(500); // 稍等半秒，让串口稳定

  // 启动时打印一块欢迎横幅和芯片自检信息
  Serial.println();
  Serial.println("========================================");
  Serial.println("  Lab 01: Hello ESP32 启动成功!");
  Serial.printf("  芯片型号: %s (Rev %d)\n", ESP.getChipModel(), ESP.getChipRevision());
  Serial.printf("  CPU 频率: %d MHz | 核心数: %d\n", ESP.getCpuFreqMHz(), ESP.getChipCores());
  Serial.printf("  Flash 大小: %d MB\n", ESP.getFlashChipSize() / (1024 * 1024));
  Serial.println("========================================");

#if !defined(RGB_BUILTIN) && defined(LED_BUILTIN)
  // 如果板载是普通单色 LED，需要把引脚设为 OUTPUT（输出模式）
  pinMode(LED_BUILTIN, OUTPUT);
#endif
}

void loop() {
  tickCount++;          // 心跳次数 +1
  ledState = !ledState; // 状态翻转：亮变灭，灭变亮

  // 根据板载灯类型点亮/熄灭（亮度 20/255，柔和不刺眼）
#ifdef RGB_BUILTIN
  #if defined(ESP_ARDUINO_VERSION_MAJOR) && (ESP_ARDUINO_VERSION_MAJOR >= 3)
    rgbLedWrite(RGB_BUILTIN, 0, 0, ledState ? 20 : 0);
  #else
    neopixelWrite(RGB_BUILTIN, 0, 0, ledState ? 20 : 0);
  #endif
#elif defined(LED_BUILTIN)
  digitalWrite(LED_BUILTIN, ledState ? HIGH : LOW);
#endif

  // 向电脑串口发送一条心跳日志
  Serial.printf("[ESP32] 心跳 #%lu | LED状态: %s | 运行时间: %lu ms\n",
                (unsigned long)tickCount,
                ledState ? "ON " : "OFF",
                (unsigned long)millis());

  // 等待一段时间再进入下一次循环
  delay(BLINK_INTERVAL_MS);
}
