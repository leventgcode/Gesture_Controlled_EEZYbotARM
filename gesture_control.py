import cv2
import mediapipe as mp
import serial
import time

# Arduino connection
arduino = serial.Serial('COM7', 9600)
time.sleep(2)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

def map_range(val, in_min, in_max, out_min, out_max):
    value = int((val - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)
    return max(0, min(180, value))

while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    z = 90
    y = 90
    x = 90
    grip = 90

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            lm = hand.landmark

            cx = lm[9].x
            cy = lm[9].y
            depth = lm[9].z

            z = map_range(cx, 0, 1, 0, 180)
            y = map_range(cy, 0, 1, 180, 0)
            x = map_range(depth, -0.08, 0.08, 0, 180)

            fingers_open = lm[8].y < lm[6].y
            grip = 0 if fingers_open else 90

            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    data = f"{z},{y},{x},{grip}\n"
    print(data.strip())
    arduino.write(data.encode())

    cv2.imshow("kamera", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
