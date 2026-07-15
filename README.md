# Arduino-Based Gesture Tracking Robotic Arm

This project transfers hand movements detected by a camera in real time to a robotic arm with an Arduino-based control system. Google’s MediaPipe library is used for hand tracking, Python for image processing, and Arduino (C++) for motor control.

---

## Project Images

![Robotic Arm Photo 1](./image/robotarm.jpg)                                        ![Robotic Arm Photo 2](./image/robotarm2.jpg)

## Project Video

View the demo video directly on GitHub:

[Demo Video](./video/gesture_control_robotic_arm.mp4)

---

### [MediaPipe Hand Tracking](https://google.github.io/mediapipe/solutions/hands)

### [EEZYbotARM](https://www.thingiverse.com/thing:1015238)

The robotic arm design is based on the EEZYbotARM model, with parts produced by 3D printing and customized for the project.

---

## How It Works

1. Frames from the camera (webcam or phone camera via DroidCam) are processed in Python using OpenCV.
2. MediaPipe detects 21 hand landmarks.
3. The hand’s position (x, y, z) and finger openness are converted to servo angles between 0–180°.
4. The calculated angles are sent to the Arduino Uno via serial port.
5. Arduino parses the incoming data and drives four SG90 servo motors accordingly.

```
Camera → Python (OpenCV + MediaPipe) → Serial Communication → Arduino (C++) → Servo Motors
```

---

## Hardware Used

<table>
  <tr>
    <td><img src="./image/doridcam.png" alt="DroidCam Screenshot" width="320"></td>
    <td><img src="./image/robotarm.png" alt="Robotic Arm Model" width="320"></td>
  </tr>
</table>

| Component | Purpose |
|---|---|
| Arduino UNO R3 | Main microcontroller |
| Arduino UNO R3 Proto Shield Kit | Circuit layout and connections |
| SG90 Servo Motor (x4) | Joint movement and grip |
| 1000 µF 25V Capacitor | Stabilize voltage fluctuations |
| 4-AA Battery Holder | External 6V power for servos |
| Jumper Cables (M-M) | Connections between components |
| DroidCam | Using phone camera as PC camera |

## Software Used

- **Python** — Image processing and motion tracking (OpenCV, MediaPipe, PySerial)
- **C++** — Microcontroller programming via Arduino IDE (Servo.h)

---

## Installation and Usage

### 1. Circuit Connections

Connect the servo signal lines to the Arduino digital pins with PWM support:

```
s1 (Z - left/right)   → Pin 3
s2 (Y - up/down)      → Pin 5
s3 (X - forward/back) → Pin 6
s4 (Grip - gripper)   → Pin 9
```

### 2. Upload the Arduino Code

Open `main.ino` in the Arduino IDE and upload it to the board. The code parses serial data in the `z,y,x,grip` format and sends it to the servos.

```cpp
Serial.begin(9600);
```

### 3. Prepare the Python Environment

Install required libraries:

```bash
pip install opencv-python mediapipe pyserial
```

### 4. Set the Camera Source

Select the camera in `gesture_control.py`:

```python
cap = cv2.VideoCapture(0)  # internal/external webcam
```

If using DroidCam, ensure your phone and PC are on the same network and use the IP/port provided by the DroidCam client.

### 5. Configure the Port (COM Port)

Enter the port where your Arduino is connected:

```python
arduino = serial.Serial('COM7', 9600)
```

### 6. Run

```bash
python gesture_control.py
```

While the program runs, the camera window draws the hand skeleton. Press **ESC** to safely close the camera and serial connection.

---

## Coordinate → Motor Angle Mapping

| Axis | Source Data | Controlled Movement |
|---|---|---|
| Z | Hand center horizontal position (x) | Base rotation (left/right) |
| Y | Hand center vertical position (y) | Arm up/down movement |
| X | MediaPipe depth data (z) | Arm forward/back reach |
| Grip | Open/closed state of the index finger | Gripper open/close |

Grip logic: if the tip of the index finger (landmark 8) is above the second joint (landmark 6), the finger is considered "open" and the gripper opens; otherwise, the gripper closes.

---

## Project Files

```
├── gesture_control.py   # Python - motion tracking and serial communication
├── main.ino            # Arduino - servo motor control
└── README.md
```




---
