import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import serial
import time

try:
    arduino = serial.Serial(port='COM3', baudrate=9600, timeout=0.1)
    time.sleep(2) 
    print("Arduino connected successfully!")
except Exception as e:
    print(f"Could not connect to Arduino: {e}")
    arduino = None

# Using the absolute full path to ensure Windows finds it immediately
model_path = r"C:\Users\User\Downloads\Coding Projects\trackerTest\face_landmarker.task" 
base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.FaceLandmarkerOptions(base_options=base_options, output_face_blendshapes=True, num_faces=1)
detector = vision.FaceLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)
print("Starting camera stream... Press 'q' to quit.")

while cap.isOpened():
    success, frame = cap.read()
    if not success: continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    detection_result = detector.detect(mp_image)
    current_state = 'N'

    if detection_result.face_blendshapes:
        blendshapes = detection_result.face_blendshapes[0]
        smile_right = next((b.score for b in blendshapes if b.category_name == 'mouthSmileRight'), 0)
        smile_left = next((b.score for b in blendshapes if b.category_name == 'mouthSmileLeft'), 0)
        avg_smile = (smile_left + smile_right) / 2

        if avg_smile > 0.30:
            current_state = 'S'
            cv2.putText(frame, f"SMILING ({avg_smile:.2f})", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            current_state = 'F'
            cv2.putText(frame, f"NOT SMILING ({avg_smile:.2f})", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    if arduino: arduino.write(current_state.encode())
    cv2.imshow('Face Expression Tracker', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
if arduino: arduino.close()
