from tkinter import*  #use to create gui
from tkinter import  ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2



class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1540x1000+0+0")

        self.root.title("face recongnisation system")


        title_lbl=Label(self.root,text="DEVELOPER",font=("times new roman",35,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1530,height=45)


        img_top=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\develooper1.jpg")
        img_top=img_top.resize((1530,1090),Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl1=Label(self.root,image=self.photoimg_top)
        f_lbl1.place(x=0,y=55,width=1530,height=1000)

#======main frame=================

        main_frame=Frame(f_lbl1,bd=2,bg="white")
        main_frame.place(x=1000,y=0,width=500,height=600)

        
        img_top11=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\user1.jpeg")
        img_top11=img_top11.resize((200,210),Image.Resampling.LANCZOS)
        self.photoimg_top1=ImageTk.PhotoImage(img_top11)

        f_lbl1=Label(main_frame,image=self.photoimg_top1)
        f_lbl1.place(x=230,y=0,width=200,height=200)


#====label===================
        dev_label=Label(main_frame,text="Hello my name is Asim",font=("times new roman",12,"bold"),bg="white")
        dev_label.place(x=0,y=5)

        dev_label=Label(main_frame,text="I am  python developer",font=("times new roman",12,"bold"),bg="white")
        dev_label.place(x=0,y=40)


        img_t=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\user2.jpg")
        img_t=img_t.resize((500,400),Image.Resampling.LANCZOS)
        self.photoimg_t=ImageTk.PhotoImage(img_t)

        f_lbl1=Label(main_frame,image=self.photoimg_t)
        f_lbl1.place(x=0,y=200,width=450,height=400)








if __name__ == "__main__":
    root =Tk()
    obj= Developer(root)
    root.mainloop() 