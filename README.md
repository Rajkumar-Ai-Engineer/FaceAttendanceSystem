# Face Recognition Attendance System

An automated, real-time face recognition attendance management system built with Python and OpenCV. The application detects and recognizes faces using computer vision to mark attendance with accurate timestamps, eliminating manual entry and proxy attendance.

---

## Features

- **Real-Time Face Detection & Recognition:** Fast and accurate face recognition via live webcam/camera feed.
- **Automated Attendance Logging:** Records user IDs, names, dates, and check-in times automatically (CSV/Excel/Database).
- **Duplicate Entry Prevention:** Prevents multiple attendance records for the same individual within a configured timeframe.
- **Dataset Collection & Training:** Built-in scripts to register new faces, capture facial datasets, and train the recognition model.
- **Intuitive Interface:** Clean visual overlays showing real-time recognition confidence and attendance status.

---

## Tech Stack

- **Language:** Python 3.8+
- **Computer Vision:** OpenCV (`cv2`)
- **Face Recognition:** `face_recognition` / `dlib` / Haar Cascades
- **Data Handling:** NumPy, Pandas
- **GUI / Database (Optional):** Tkinter / PyQt / SQLite / CSV

---

## Project Structure

```text
FaceAttendanceSystem/
│
├── dataset/              # Captured face images organized by user
├── models/               # Pre-trained models or exported face encodings
├── attendance/           # Generated attendance logs (.csv)
├── src/
│   ├── capture_faces.py  # Script to collect face samples for new users
│   ├── train_model.py    # Generates face encodings / trains model
│   └── main.py           # Real-time face recognition and attendance logger
│
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
