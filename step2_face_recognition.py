import cv2
import os
import time
from deepface import DeepFace

print("📸 স্মার্ট লাইব্রেরি ফেস রিকগনিশন চালু হচ্ছে...")
print("👉 ক্যামেরার সামনে ৩ সেকেন্ড স্থির হয়ে তাকান...")

cap = cv2.VideoCapture(0)
start_time = time.time()
captured_frame = None

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ ক্যামেরা পাওয়া যাচ্ছে না।")
        break

    elapsed = time.time() - start_time
    remaining = max(0, 3 - int(elapsed))

    display_frame = frame.copy()
    cv2.putText(display_frame, f"Scanning Face in {remaining}s...", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 200, 0), 2)
    cv2.imshow("AI Face Recognition", display_frame)
    cv2.waitKey(1)

    if elapsed >= 3:
        captured_frame = frame
        break

cap.release()
cv2.destroyAllWindows()

if captured_frame is not None:
    temp_img = "temp_scan.jpg"
    cv2.imwrite(temp_img, captured_frame)
    print("🔍 ডেটাবেসের সাথে চেহারা মেলানো হচ্ছে...")

    try:
        # Facenet512 মডেল অনেক বেশি নির্ভুল এবং দ্রুত কাজ করে
        results = DeepFace.find(
            img_path=temp_img,
            db_path="student_faces",
            model_name="Facenet512",
            enforce_detection=False,
            silent=True
        )

        if len(results) > 0 and not results[0].empty:
            matched_path = results[0].iloc[0]['identity']
            filename = os.path.basename(matched_path)
            name_without_ext = os.path.splitext(filename)[0]

            parts = name_without_ext.rsplit("_", 1)
            student_name = parts[0].replace("_", " ")
            student_id = parts[1] if len(parts) > 1 else "Unknown"

            print(f"\n✅ স্বাগতম, {student_name}! (Student ID: {student_id})")
        else:
            print("\n❌ দুঃখিত, আপনার চেহারা সিস্টেমে পাওয়া যায়নি।")

    except Exception as e:
        print(f"⚠️ একটি সমস্যা হয়েছে: {e}")

    if os.path.exists(temp_img):
        os.remove(temp_img)
