from tkinter import*  #use to create gui
from tkinter import  ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2



class Help:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1540x1000+0+0")

        self.root.title("face recongnisation system")


        title_lbl=Label(self.root,text="HELP DESK",font=("times new roman",35,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1530,height=45)


        img_top=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\helpdesk2.jpg")
        img_top=img_top.resize((1530,1050),Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl1=Label(self.root,image=self.photoimg_top)
        f_lbl1.place(x=0,y=55,width=1530,height=1050)

        dev_label=Label(f_lbl1,text="WRITE US ON THIS EMAIL:asim15072003@gmail.com",font=("times new roman",12,"bold"),bg="white")
        dev_label.place(x=650,y=550,width=410,height=40)





if __name__ == "__main__":
    root =Tk()
    obj= Help(root)
    root.mainloop() 