import face_recognition
import cv2 as cv
import numpy as np
import pickle
import cvzone as cvz

print("Loading Encode File....")
try:
    with open("Files/encode.p", "rb") as file:
        EncodeListWithID = pickle.load(file)
    print("Loaded the Encoded File..")
    Student_id, EncodeListKnown = EncodeListWithID
    print("Student IDs:", Student_id)

    # Check if lengths of EncodeListKnown and Student_id match
    if len(EncodeListKnown) != len(Student_id):
        print("Error: Mismatch between number of encodings and student IDs.")
        exit()
except Exception as e:
    print(f"Error loading encode file: {e}")
    exit()

cam = cv.VideoCapture(0)
if not cam.isOpened():
    print("Error: Could not open webcam.")
    exit()

cam.set(3, 640)
cam.set(4, 480)

while True:
    ret, frame = cam.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    img_s = cv.resize(frame, (0, 0), None, 0.25, 0.25)
    img_s = cv.cvtColor(img_s, cv.COLOR_BGR2RGB)

    face_cur = face_recognition.face_locations(img_s)
    face_enc_cur = face_recognition.face_encodings(img_s, face_cur)

    for face_loc, faceenc in zip(face_cur, face_enc_cur):
        matches = face_recognition.compare_faces(EncodeListKnown, faceenc)
        face_dis = face_recognition.face_distance(EncodeListKnown, faceenc)

        if len(face_dis) == 0:
            print("No faces detected.")
            continue

        MATCH_INDEX = np.argmin(face_dis)
        print("Match Index:", MATCH_INDEX)

        if matches[MATCH_INDEX] and MATCH_INDEX < len(Student_id):
            print("Matching...")
            y1, x2, y2, x1 = face_loc
            y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
            bbox = x1, y1, x2 - x1, y2 - y1
            frame = cvz.cornerRect(frame, bbox, rt=0)
            cvz.putTextRect(frame, Student_id[MATCH_INDEX], (x1, y1 - 10))
        else:
            print("No match found or invalid index.")

    cv.imshow("Face Recognition", frame)
    if cv.waitKey(1) & 0xff == ord('r'):
        print("Exiting...")
        break

cam.release()
cv.destroyAllWindows()