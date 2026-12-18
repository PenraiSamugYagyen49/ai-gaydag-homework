import cv2
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification

# โหลดโมเดล
processor = AutoImageProcessor.from_pretrained("NitharsanY2023/waste-classification")
model = AutoModelForImageClassification.from_pretrained("NitharsanY2023/waste-classification")

# เปิดกล้อง
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # แปลงรูปภาพจาก OpenCV (BGR) เป็น RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # เตรียม input สำหรับโมเดล
    inputs = processor(images=rgb_frame, return_tensors="pt")

    # ทำการพยากรณ์
    with torch.no_grad():
        outputs = model(**inputs)

        # แปลงผลลัพธ์เป็นชื่อคลาสและความมั่นใจ
    probs = outputs.logits.softmax(-1)[0]
    idx = probs.argmax().item()
    label = model.config.id2label[idx]
    score = probs[idx].item()

    # แสดงผลบนภาพ
    cv2.putText(frame, f"{label} {score * 100:.1f}%", (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Waste Classification", frame)

    # กด q เพื่อออกจากโปรแกรม
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()