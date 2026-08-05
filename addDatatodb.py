import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("real_time_key.json")
firebase_admin.initialize_app(cred,{
    "databaseURL":"https://real-time-attendance-59a28-default-rtdb.firebaseio.com/"
})

ref = db.reference("Students")

data = {
    '321654':
        {
            "name":"Murtaza Hasan",
            "Major":"Robotics",
            "starting_year":2017,
            "total_attendance":6,
            "Standing":"G",
            "Year":4,
            "Last_attended_time":"2022-12-11 00:54:34"
        },
        
        '591803':
        {
            "name":"Rajkumar",
            "Major":"AI&DS",
            "starting_year":2018,
            "total_attendance":7,
            "Standing":"G",
            "Year":3,
            "Last_attended_time":"2022-12-11 00:54:34"
        },
        
        '852741':
        {
            "name":"Emily",
            "Major":"Economics",
            "starting_year":2020,
            "total_attendance":4,
            "Standing":"B",
            "Year":2,
            "Last_attended_time":"2022-12-11 00:54:34"
        },
        
        '963852':
        {
            "name":"Elon Mask",
            "Major":"Physics",
            "starting_year":2016,
            "total_attendance":10,
            "Standing":"B",
            "Year":4,
            "Last_attended_time":"2022-12-11 00:54:34"
        }
        
}


for key,values in data.items():
    ref.child(key).set(values)