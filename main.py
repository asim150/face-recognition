from tkinter import *
from tkinter import ttk
import tkinter
import tkinter.messagebox
from PIL import Image, ImageTk
from time import strftime
from datetime import datetime
from student import Student
from face_recongnition import Face_Recognition
from train import Train
from attendance import Attendance
from developer import Developer
from help import Help
import os
import cv2
class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x1000+0+0")
        self.root.title(" Face Recognition Attendance System")

        # First image
        img = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\font1.jpg")
        img = img.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # Second image
        img1 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\scan3.jpg")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=500, y=0, width=550, height=130)

        # Third image
        img2 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\up6.png")
        img2 = img2.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=1000, y=0, width=550, height=130)

        # Background image
        img3 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\bg2.jpg")
        img3 = img3.resize((1700, 850), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1700, height=850)

        # Adding label over background image
        title_lbl = Label(bg_img, text="SMART ATTENDANCE SYSTEM SOFTWARE", font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=2, y=0, width=1430, height=45)


        #====time========#

        def time():
            string=strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000,time)
        
        lbl=Label(title_lbl,font=("times new roman",12,"bold"),bg="white",fg="blue")
        lbl.place(x=0,y=0,width=100,height=50)
        time()

        # Buttons

        # Student Details button
        img4 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\student11.jpg")
        img4 = img4.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img, image=self.photoimg4, command=self.student_details, cursor="hand2")
        b1.place(x=170, y=100, width=220, height=220)

        b1_2 = Button(bg_img, text="Student Details", cursor="hand2", command=self.student_details, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_2.place(x=170, y=300, width=220, height=40)

        # Detect Face button
        img5 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\face_scan.jpg")
        img5 = img5.resize((200, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.face_data)
        b2.place(x=470, y=100, width=220, height=220)

        b2_2 = Button(bg_img, text="Face Detect", cursor="hand2",command=self.face_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b2_2.place(x=470, y=300, width=220, height=40)

        # Attendance button
        img6 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\attendence.jpg")
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b3 = Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance_data)
        b3.place(x=770, y=100, width=220, height=220)

        b3_2 = Button(bg_img, text="Attendance", cursor="hand2",command=self.attendance_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b3_2.place(x=770, y=300, width=220, height=40)

        # Help Desk button
        img7 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\helpme.png")
        img7 = img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b4 = Button(bg_img, image=self.photoimg7, cursor="hand2",command=self.help_data)
        b4.place(x=1070, y=100, width=220, height=220)

        b4_2 = Button(bg_img, text="Help Desk", cursor="hand2",command=self.help_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_2.place(x=1070, y=300, width=220, height=40)

        # Train Data button
        img8 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\traindata.jpg")
        img8 = img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b4 = Button(bg_img, image=self.photoimg8, cursor="hand2", command=self.train_data)
        b4.place(x=170, y=400, width=220, height=220)

        b4_2 = Button(bg_img, text="Train", cursor="hand2", command=self.train_data,font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_2.place(x=170, y=600, width=220, height=40)

        # Photos button
        img9 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\photos.jpg")
        img9 = img9.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b4 = Button(bg_img, image=self.photoimg9, cursor="hand2",command=self.open_img)
        b4.place(x=470, y=400, width=220, height=220)

        b4_2 = Button(bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_2.place(x=470, y=600, width=220, height=40)

        # Developer button
        img10 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\developer.jpg")
        img10 = img10.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b4 = Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer_data)
        b4.place(x=770, y=400, width=220, height=220)

        b4_2 = Button(bg_img, text="Developer", cursor="hand2",command=self.developer_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_2.place(x=770, y=600, width=220, height=40)

        # Exit button
        img11 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\exit.jpg")
        img11 = img11.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b4 = Button(bg_img, image=self.photoimg11, cursor="hand2",command=self.iExit)
        b4.place(x=1070, y=400, width=220, height=220)

        b4_2 = Button(bg_img, text="Exit", cursor="hand2",command=self.iExit, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_2.place(x=1070, y=600, width=220, height=40)

    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition", "Are you sure you want to exit this project", parent=self.root)
        if self.iExit>0:
            self.root.destroy()
            return
        else:
            return


    ######### Function for student details ############

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)


    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)


    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)

    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)



if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()






