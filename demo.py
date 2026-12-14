import cv2
from ultralytics import YOLO

model = YOLO("runs/detect/train/weights/best.pt")
cap = cv2.VideoCapture(0)

while True:
    ok, frame = cap.read()
    if not ok:
        print("No frame from camera")
        break

    results = model(frame, conf=0.4, verbose=False)
    picture = results[0].plot()

    if len(results[0].boxes) > 0:
        text = "FAIL - defect found"
        color = (0, 0, 255)
    else:
        text = "PASS"
        color = (0, 200, 0)

    cv2.putText(picture, text, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
    cv2.imshow("Steel defect inspection", picture)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
