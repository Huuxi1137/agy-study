"""Simple serial monitor for ESP32 learning labs."""

import argparse
import sys
import time
import serial


def main() -> int:
    # Ensure Chinese output works nicely on Windows PowerShell consoles
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="ESP32 Serial Monitor (pyserial)")
    parser.add_argument("--port", default="COM3", help="Serial port (default: COM3)")
    parser.add_argument("--baud", type=int, default=115200, help="Baud rate (default: 115200)")
    parser.add_argument("--seconds", type=float, default=0, help="Auto-exit after N seconds (0 = until Ctrl+C)")
    parser.add_argument("--reset", action="store_true", help="Pulse RTS to reset ESP32 on connect")
    args = parser.parse_args()

    try:
        with serial.Serial() as ser:
            ser.port = args.port
            ser.baudrate = args.baud
            ser.timeout = 0.5
            # Keep DTR/RTS inactive initially to avoid accidental download mode
            ser.dtr = False
            ser.rts = False
            ser.open()

            if args.reset:
                ser.dtr = False
                ser.rts = True
                time.sleep(0.1)
                ser.rts = False

            print(f"[monitor] Connected to {args.port} @ {args.baud} bps (Ctrl+C to exit)")
            start = time.time()
            while True:
                line = ser.readline()
                if line:
                    sys.stdout.write(line.decode("utf-8", errors="replace"))
                    sys.stdout.flush()
                if args.seconds > 0 and (time.time() - start) >= args.seconds:
                    print("\n[monitor] Timed exit; port released.")
                    break
    except KeyboardInterrupt:
        print("\n[monitor] Disconnected by user.")
    except serial.SerialException as exc:
        print(f"[monitor] Serial error on {args.port}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
