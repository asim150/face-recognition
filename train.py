from tkinter import*
from tkinter import ttk,Tk, Button,Label
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
print(cv2.__version__)
print(dir(cv2.face))  # This should list LBPHFaceRecognizer_create and others

import os
import numpy as np



class Train:
    def __init__(self,root):
         self.root=root
         self.root.geometry("1540x1000+0+0")
         self.root.title("face recongnisation system")

         title_lbl=Label(self.root,text="Train Data Set",font=("times new roman",35,"bold"),bg="white",fg="red")
         title_lbl.place(x=0,y=0,width=1530,height=45)


         img_top=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\scan222.jpg")
         img_top=img_top.resize((1530,420),Image.Resampling.LANCZOS)
         self.photoimg_top=ImageTk.PhotoImage(img_top)

         f_lbl1=Label(self.root,image=self.photoimg_top)
         f_lbl1.place(x=0,y=55,width=1530,height=420)
#====button====================================#
         b4_2 = Button(self.root, text="Train Data",command=self.train_classifier, cursor="hand2", font=("times new roman", 30, "bold"), bg="red", fg="white")
         b4_2.place(x=0, y=450, width=1530, height=60)
         
         img_bottom=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\up6.png")
         img_bottom=img_bottom.resize((1530,420),Image.Resampling.LANCZOS)
         self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)

         f_lbl1=Label(self.root,image=self.photoimg_bottom)
         f_lbl1.place(x=0,y=509,width=1530,height=420)



            #function=====
    def train_classifier(self):
        data_dir = ("data")
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]
        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L') # Convert to grayscale
            # Resize the image to a fixed size (e.g., 200x200)
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])
           # "C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\data\user.1.1.jpg"
           # 0 index                                                             1 index

            faces.append(imageNp)
            ids.append(id)

            cv2.imshow("Training", imageNp) 
            cv2.waitKey(1) == 13
            
        ids = np.array(ids) 

        # Train the model
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)     

        # Save the model to a file
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!")

        # Close the window after training
        #cv2.destroyAllWindows()
        # Call the function to train the classifier
       # self.train_classifier()






if __name__ == "__main__":
    root =Tk()
    obj= Train(root)
    root.mainloop() 