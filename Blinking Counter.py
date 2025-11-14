import cv2 as cv


face_cascade = cv.CascadeClassifier(cv.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv.CascadeClassifier(cv.data.haarcascades + "haarcascade_eye_tree_eyeglasses.xml")


cap = cv.VideoCapture(0)

blink_count = 0
eye_closed = False
eye_frames = 0   
threshold_frames = 3  

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(80,80))

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(20, 20)   
        )

        # ---------- blink logic ----------
        if len(eyes) == 0:
            eye_frames += 1
        else:
            if eye_closed and eye_frames >= threshold_frames:
                blink_count += 1
            eye_frames = 0
            eye_closed = False

        if eye_frames >= threshold_frames:
            eye_closed = True

     
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv.putText(frame, f"Blinks: {blink_count}", (10, 30),
               cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv.imshow("Blink Detection", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()
