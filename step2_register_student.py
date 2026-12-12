import cv2
import os
import time

os.makedirs("student_faces", exist_ok=True)

print("--- স্মার্ট লাইব্রেরি স্টুডেন্ট রেজিস্ট্রেশন ---")
student_name = input("শিক্ষার্থীর নাম লিখুন (যেমন: Ankit): ").strip()
student_id = input("স্টুডেন্ট আইডি লিখুন (যেমন: 101): ").strip()

cap = cv2.VideoCapture(0)
print("\n📸 ক্যামেরা চালু হচ্ছে... ৩ সেকেন্ড ক্যামেরার দিকে তাকিয়ে থাকুন!")

start_time = time.time()
while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ ক্যামেরা থেকে ছবি পাওয়া যাচ্ছে না।")
        break

    elapsed = time.time() - start_time
    remaining = max(0, 3 - int(elapsed))

    display_frame = frame.copy()
    cv2.putText(display_frame, f"Capturing in {remaining}s... Look at Camera", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.imshow("Student Registration", display_frame)
    cv2.waitKey(1)

    if elapsed >= 3:
        filename = f"student_faces/{student_name}_{student_id}.jpg"
        cv2.imwrite(filename, frame)
        print(f"✅ ৩ সেকেন্ড পর সফলভাবে ছবি সেভ হয়েছে: {filename}")
        break

cap.release()
cv2.destroyAllWindows()
