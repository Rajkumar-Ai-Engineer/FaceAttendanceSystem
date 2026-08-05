import os
import face_recognition
import cv2
import pickle
import numpy as np
from pymongo import MongoClient 
from datetime import datetime
import cvzone
from cvzone.FPS import FPS
import time


client = MongoClient(host="localhost", port=27017)
db = client["Attendance_system"]
collection = db["Attendance"]


Frame_FPS = FPS()


def add_to_db(name: str):
    document = {
        "Name": name,
        "Time": datetime.now().strftime("%H:%M"),
        "Date": datetime.now().strftime("%Y-%m-%d")  # Fixed date format
    }
    res = collection.insert_one(document)
    print(f"Attendance Marked for {name}, ID: {res.inserted_id}")


with open("Encodings.pkl", 'rb') as file:
    Embeddings_full = pickle.load(file)

Embeddings = Embeddings_full[0]
Names_list = Embeddings_full[1]


marked_list = []


cam = cv2.VideoCapture(0)

while True:
    ret, img = cam.read()
    if not ret:
        print("Failed to grab frame. Exiting...")
        break

    img_s = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_s = cv2.resize(img_s, (0, 0), fx=0.5, fy=0.5)  

    face_cur = face_recognition.face_locations(img_s)
    face_enco = face_recognition.face_encodings(img_s, face_cur)

    for faceloc, faceenc in zip(face_cur, face_enco):
        matches = face_recognition.compare_faces(Embeddings, faceenc)
        facedistance = face_recognition.face_distance(Embeddings, faceenc)
        match_id = np.argmin(facedistance)

        if matches[match_id]:  
            y1, x2, y2, x1 = [coord * 2 for coord in faceloc]  
            bbox = x1, y1, x2 - x1, y2 - y1
            img = cvzone.cornerRect(img, bbox, rt=0)

            name = Names_list[match_id]
            if name not in marked_list:
                cvzone.putTextRect(img, "Loading...", (x1, y1 - 10))
                add_to_db(name)
                print("Attendance Marked")
                marked_list.append(name)

                time.sleep(5)  

            cvzone.putTextRect(img, name, (x1, y1 - 10))

    _, img = Frame_FPS.update(img)
    cv2.imshow("Attendance System", img)

    if cv2.waitKey(1) & 0xFF == ord('r'):
        break

# Release Resources
cam.release()
cv2.destroyAllWindows()
client.close()  # Close MongoDB connection
