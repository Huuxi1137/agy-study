# Practice Cases (English Writing & Thinking Drills)

Try answering these in plain English first — short, simple sentences beat fancy jargon. Copy [`02-one-page-worksheet.md`](./02-one-page-worksheet.md) and work through at least one case without looking up existing tutorials first.

---

## Case 1 — What Is the Real Minimum Cost of an ESP32 AI Voice Assistant?

> Related folders: [`../../study-02-esp32-ai-hardware/README.md`](../../study-02-esp32-ai-hardware/README.md) and [`../../esp32-rpi-lab/00-notes/02-board-profile.md`](../../esp32-rpi-lab/00-notes/02-board-profile.md)

- **Common copied belief**: "To build AI hardware, I need a full robot kit, a 3D printer, a custom PCB, and deep embedded C++ and server skills before I start."
- **Guided breakdown**:
  1. **State the real goal without naming any solution**: Do you want a talking toy, or do you want an AI system that can read sensors and act in the physical world?
  2. **Circle what you already have**: You already own a working **`ESP32-S3 N16R8`** board (16 MB Flash, 8 MB PSRAM, `COM3` ready). Which "problems" disappear immediately?
  3. **Split it into parts (Section 05)**: Audio input, audio output, networking, LLM inference, power, and enclosure. Which part actually costs the most over time? (Hint: it is rarely the microcontroller.)
  4. **Design a 1-hour test (Section 11)**: With no screen, no speaker, and no printed case, how could you prove tonight that an AI command can change the onboard RGB LED?

---

## Case 2 — Do You Really Need a Real Robot Arm to Learn Robotics?

> Related folder: [`../../study-03-gemini4-robotics/README.md`](../../study-03-gemini4-robotics/README.md)

- **Common copied belief**: "To learn robotics engineering, you need a university lab, a big budget, and a real arm on your desk from day one."
- **Guided breakdown**:
  1. **Separate the goal from the tool**: Do you want hardware sitting on your desk, or do you want the skill of building a simulation, testing perception, and closing a control loop?
  2. **Run the Five Questions (Section 17)** on the belief **"You cannot learn robotics without real hardware"**: Who gains if you believe it? What would prove it wrong? What would you do if it were not true?
  3. **Compare against the Minimum (Section 08)**: Pure 3D simulation (MuJoCo + Build123d = `` `$0` `` in tools) vs. buying an SO-101 arm (`` `$100–$500` ``, excluding a 3D printer and shipping). Where is crashing cheapest and fastest?
  4. **Set a clear gate**: What exact simulation result (for example, 10 out of 10 random cube sorts passing in MuJoCo) must happen *before* you spend money on a real arm?

---

## Case 3 — Your Own Stuck Problem

Pick one problem from your study, research, work, or daily life that has been stuck for more than a week:

1. **Section 01 check**: Which part of your current plan are you only doing because others do it?
2. **Section 07 check**: Is there a "grandmother's small pan" rule hiding in your constraints?
3. **Section 10 check**: Explain the problem in three simple English sentences with no technical jargon. Where do you reach for a hard word?
4. **Section 11 check**: What is the smallest test you can run in under two hours this week?

---

## Self-Check Rubric

- [ ] My real goal sentence does *not* mention any specific tool or solution
- [ ] I crossed out at least 2 beliefs I previously treated as obvious facts
- [ ] I compared my current approach against the smallest possible Minimum version
- [ ] My next step is a small, cheap, falsifiable test — not an all-in commitment
- [ ] I explained my final idea in plain English that a beginner could follow
