# Bluetooth Auto

Run `python auto_panel.py` with the dependencies in `vision/requirements.txt` installed. See [Bluetooth setup](BLUETOOTH_TESTING.md) and [Gemini voice](GEMINI_VOICE.md). The default USB camera index is 1. Choose the outgoing Bluetooth port in the control panel.

Click Enable and hold W, A, S or D to drive. Release the keys to stop. Click STOP or press Space outside text fields to disable. The timer counts up. Losing the Bluetooth link disables the robot.

## Older ESP-NOW setup



Everything lives in `C:\Users\budhu\MiniBot\`.

## Every time you want the control page

Open a terminal in `C:\Users\budhu\MiniBot\2026-Competition-Robot-Codes` and run:

```
C:\Users\budhu\AppData\Local\Programs\Python\Python312\python.exe vision\web_ui.py
```

That already uses the right defaults: **camera 1** (the USB camera; the built-in
laptop camera is camera 0), **COM6** (the dongle), **640x480** and **exposure -4**.

### Why those camera settings

The USB camera only offers YUY2, not MJPEG, so frame rate is bandwidth limited:
1280x720 runs at 10 fps, 640x480 at 16 fps. The firmware stops driving when the pose
is older than 300 ms, so 10 fps leaves only 3 frames of margin - hence 640x480.
Higher frame rate costs tag detection range, so if the tag is missed at distance,
try `--width 1280 --height 720`.

Exposure is set manually because this camera's auto exposure measured *darker* than
manual. Default -4. Less negative is brighter: `--exposure -2` for a dim room, -6 if
it is blown out. If the picture looks almost black, this is the setting to change.

Those only change if you move the dongle to a different USB port or unplug the USB
camera. Override either without editing anything:

```
C:\Users\budhu\AppData\Local\Programs\Python\Python312\python.exe vision\web_ui.py --port COM7 --camera 0
```

To find the dongle's port after moving it, run `MiniBot\shortcuts\List COM Ports.bat`
and look for the `USB-SERIAL CH340` entry. The COM4 / COM5 / COM10 / COM11 ones are
Bluetooth and are always present.

Takes 10-20 seconds while the camera starts, then prints `open http://localhost:8000`.
Open that in a browser. Ctrl+C in the terminal to stop, or the camera stays claimed.

Or just double-click `MiniBot\shortcuts\MiniBot Control.bat`, which runs the same thing.

## What you do on the page

Left half is the camera, right half is a live map of the field. The map is a view
only - it cannot command the robot. All input happens on the camera.

1. **Calibrate.** Stand the robot on each of 4 known field points, press Capture
   each time. The status pill goes green at 4/4. Nothing works before this.
2. **Enable** using the button.
3. **Draw a path** (P). Click the dot on the AprilTag, move to stretch the line,
   click to place a point. Keep clicking to chain turns. Z undoes a point,
   Esc leaves draw mode.
4. **Run** (R). The robot drives the path itself.
5. Or skip the path: click anywhere on the camera to drive there, or press 1-6
   for a platform.

C cancels the current goal, Space disables outside text fields.

## Flashing the two boards

Use the launchers in `MiniBot\shortcuts\`. Each lists the COM ports and picks the
right board type for you.

| Board | Launcher | Board type |
|---|---|---|
| LoR Core V3 - autonomy | `Flash Robot - AUTO.bat` | `esp32-bluepad32:esp32:esp32` |
| LoR Core V3 - teleop | `Flash Robot - TELEOP.bat` | `esp32-bluepad32:esp32:esp32` |
| Spare ESP32 - dongle | `Flash Dongle.bat` | plain `esp32:esp32:esp32` |

### The dongle is not ready to flash yet

`ROBOT_MAC_STR` in `EspNowDongle/EspNowDongle.ino` is still the placeholder
`AA:BB:CC:DD:EE:FF`. The dongle checks for this and refuses to forward anything,
fast-blinking its LED, so flashing it now gives you a board that does nothing.

Order:

1. Flash the robot with `Flash Robot - AUTO.bat`.
2. Serial Monitor at 115200. It prints
   `robot MAC (put this in the dongle sketch): XX:XX:XX:XX:XX:XX`
   and reprints every 3 s until it hears a packet.
3. Paste that into `ROBOT_MAC_STR` at the top of `EspNowDongle.ino`.
4. Flash the dongle with `Flash Dongle.bat` - it refuses to run while the
   placeholder is still there, so it will tell you if you skipped step 3.
5. Leave the dongle plugged into the laptop. That USB is the data link, not just
   power. Solid LED means packets are flowing; it also prints
   `# sent N failed M` every 2 s.

The robot needs its battery for anything that moves. USB alone runs the logic but
browns out under six motors.
