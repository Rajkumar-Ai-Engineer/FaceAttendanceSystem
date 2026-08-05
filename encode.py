import numpy as np
import cv2
import face_recognition
import os
import pickle
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
from firebase_admin import storage

cred = credentials.Certificate("real_time_key.json")
firebase_admin.initialize_app(cred,{
    "databaseURL":"https://real-time-attendance-59a28-default-rtdb.firebaseio.com/",
    "storageBucket":"real-time-attendance-59a28.appspot.com"
})



folder_path = "Images"
img_path_lis = os.listdir(folder_path)
images_list = []
student_id = []

for path in img_path_lis:
    images_list.append(cv2.imread(os.path.join(folder_path,path)))
    student_id.append(os.path.splitext(path)[0])
    
    fileName = f'{folder_path}/{path}'
    bucket = storage.bucket()
    blob = bucket.blob(fileName)
    blob.upload_from_filename(fileName)
    

def findEncoding(images_list):
    EncodeList =[]
    for img in images_list:
        img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        EncodeList.append(encode)
        
    return EncodeList

print("encoding started")
encodeListKnown = findEncoding(images_list)
print("encoding finished")

# print(student_id)
# print(encodeListKnown)
EncodedList = [encodeListKnown,student_id]

file = open("Files\encode.p","wb")
pickle.dump(EncodedList,file)