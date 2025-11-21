from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from datetime import datetime
import cv2
import numpy as np
import time


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1540x1000+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Left image
        img_left = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\face_scan.jpg")
        img_left = img_left.resize((650, 900), Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        Label(self.root, image=self.photoimg_left).place(x=0, y=50, width=650, height=900)

        # Right image
        img_right = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\face2.jpg")
        img_right = img_right.resize((950, 900), Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        Label(self.root, image=self.photoimg_right).place(x=650, y=50, width=800, height=900)

        # Face Recognition Button
        Button(self.root, text="Face Recognition", cursor="hand2", command=self.face_recog,
               font=("times new roman", 18, "bold"), bg="dark green", fg="white").place(x=800, y=800, width=200, height=40)

    # Mark Attendance
    def mark_attendance(self, id_val, roll, name, dep):
        with open("Attendance.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = [line.split(",")[0] for line in myDataList]
            if id_val not in name_list:
                now = datetime.now()
                d1 = now.strftime("%H:%M:%S")
                f.writelines(f"\n{id_val},{roll},{name},{dep},{d1},Present")
        messagebox.showinfo("Attendance", "Attendance marked successfully!")

    # Recognize function

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_img, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                ide, predict = clf.predict(gray_img[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Asimrock9919@",
                    database="face_recongnization"
                )
                my_cursor = conn.cursor()

                my_cursor.execute("SELECT name FROM student WHERE id=%s", (ide,))
                res_n = my_cursor.fetchone()
                n = res_n[0] if res_n else "Unknown"

                my_cursor.execute("SELECT roll_no FROM student WHERE id=%s", (ide,))
                res_r = my_cursor.fetchone()
                r = res_r[0] if res_r else "Unknown"

                my_cursor.execute("SELECT dep FROM student WHERE id=%s", (ide,))
                res_d = my_cursor.fetchone()
                d = res_d[0] if res_d else "Unknown"

                my_cursor.execute("SELECT id FROM student WHERE id=%s", (ide,))
                res_i = my_cursor.fetchone()
                i = res_i[0] if res_i else "Unknown"

                conn.close()

                if confidence > 77:
                    cv2.putText(img, f"ID:{i}", (x, y - 70), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
                    cv2.putText(img, f"Roll:{r}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
                    cv2.putText(img, f"Name:{n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
                    cv2.putText(img, f"Dep:{d}", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 3)

                coord = [x, y, w, h]
            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
        video_cap = cv2.VideoCapture(0)
        while True:
            ret, img = video_cap.read()
            if not ret:
                break
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            key = cv2.waitKey(1) & 0xFF
            if key == 13 or key == 27:  # Press Enter or Esc to exit
                break

        video_cap.release()
        cv2.destroyAllWindows()


  


            

            


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
