import cv2
import time
cap = cv2.VideoCapture(0)

# load the built-in face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

last_shown = None
popup_visible = False
popup_duration = 3 

def detect_face(frame, face_cascade):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 3)
        cv2.putText(frame, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
    return frame, faces 

def detect_eyes(frame, gray, faces, eye_cascade):
    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
        for (ex, ey, ew, eh) in eyes:
            # writing the rectangle for the eyes
            cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
            cv2.putText(frame, 'Eye', (x+ex, y+ey-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    return frame

def main():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        frame, faces = detect_face(frame, face_cascade)
        frame = detect_eyes(frame, gray, faces, eye_cascade)
        cv2.imshow('Webcam', frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

# frame, faces = detect_face(frame, face_cascade)


# while True:
#     ret, frame = cap.read()
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     smile_detected = False

#     # detect faces
#     faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
#     for (x, y, w, h) in faces:
        
#         cv2.putText(frame, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
#         cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 3)

#         # detect eyes within the face region

#         roi_gray = gray[y:y+h, x:x+w]
#         roi_color = frame[y:y+h, x:x+w]
#         eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
#         for (ex, ey, ew, eh) in eyes:
#             # writing the rectangle for the eyes
#             cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
#             cv2.putText(frame, 'Eye', (x+ex, y+ey-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

#         smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.7, minNeighbors=20, minSize=(25, 25))

#         if len(smiles) > 0:
#             smile_detected = True
        
#         # for (sx, sy, sw, sh) in smiles:
#         #     cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 2)
#         #     cv2.putText(frame, 'Smile :)', (x+sx, y+sy-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

#     if smile_detected and not popup_visible:
#         last_shown = time.time()
#         cv2.imshow('Popup', cv2.imread('popup.jpeg'))
#         popup_visible = True

#     if popup_visible and time.time() - last_shown > 1:
#         cv2.destroyWindow('Popup')
#         popup_visible = False

#     cv2.imshow('Webcam', frame)

#     key = cv2.waitKey(1)

#     if key == ord('q'):
#         break
