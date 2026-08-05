import os
import face_recognition
import cv2
import pickle


folder_path = "Images"
img_check   = os.listdir(folder_path)


img_list = []
name_list = []

for path in img_check:
    img_list.append(cv2.imread(os.path.join(folder_path,path)))
    name_list.append(os.path.splitext(path)[0])
    
def find_enc(images_list):
    Encode = []
    for img in images_list:
        img  = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        encode_im = face_recognition.face_encodings(img)[0]
        Encode.append(encode_im)
    return Encode

print("encoding started")
embedding_file = find_enc(img_list)
print("encoding finished")

Encodings_List = [embedding_file,name_list]

with open("Encodings.pkl",'wb') as file:
    pickle.dump(Encodings_List,file)
print("Completed.....")


