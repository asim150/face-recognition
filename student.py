from tkinter import*  #use to create gui
from tkinter import  ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Student:
   def __init__(self,root):
         self.root=root
         self.root.geometry("1540x1000+0+0")

         self.root.title("face recongnisation system")

         ######### variable #######
         
         self.var_dep=StringVar()
         self.var_course=StringVar()
         self.var_year=StringVar()
         self.var_id=StringVar()
         self.var_roll_no=StringVar()
         self.var_phone=StringVar()
         self.var_sem=StringVar()
         self.var_div=StringVar()
         self.var_photo=StringVar()
         self.var_address=StringVar()
         self.var_dob=StringVar()
         self.var_gender=StringVar()
         self.var_teacher=StringVar()
         self.var_name=StringVar()
         self.var_email=StringVar()

         
         
            #first image
         img=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\nature1.jpg")
         img=img.resize((500,130),Image.Resampling.LANCZOS)
         self.photoimg=ImageTk.PhotoImage(img)

         f_lbl=Label(self.root,image=self.photoimg)
         f_lbl.place(x=0,y=0,width=500,height=130)

          #second img
         img1=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\scan222.jpg")
         img1=img1.resize((500,130),Image.Resampling.LANCZOS)
         self.photoimg1=ImageTk.PhotoImage(img1)

         f_lbl1=Label(self.root,image=self.photoimg1)
         f_lbl1.place(x=500,y=0,width=500,height=130)

          #third img
         img2=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\nature1.jpg")
         img2=img2.resize((500,130),Image.Resampling.LANCZOS)
         self.photoimg2=ImageTk.PhotoImage(img2)

         f_lbl2=Label(self.root,image=self.photoimg2)
         f_lbl2.place(x=1000,y=0,width=550,height=130)

                  #bg img
         img3=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\ng3.jpg")
         img3=img3.resize((1700,850),Image.Resampling.LANCZOS)
         self.photoimg3=ImageTk.PhotoImage(img3)

         bg_img=Label(self.root,image=self.photoimg3)
         bg_img.place(x=0,y=130,width=1700,height=850)

          #adding label over bg img
         title_lbl=Label(bg_img,text="STUDENT DETAIL MANAGEMENT",font=("times new roman",35,"bold"),bg="white",fg="red")
         title_lbl.place(x=0,y=0,width=1530,height=45)

            #creating frame
         main_frame=Frame(bg_img,bd=2)
         main_frame.place(x=30,y=50,width=1480,height=900)
        
        #left label frame
         left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
         left_frame.place(x=10,y=10,width=670,height=650)

        #left frame image
         img_left=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\up3.jpg")
         img_left=img_left.resize((720,160),Image.Resampling.LANCZOS)
         self.photoimg_left=ImageTk.PhotoImage(img_left)

         f_lbl1=Label(left_frame,image=self.photoimg_left)
         f_lbl1.place(x=0,y=0,width=720,height=170)

        #current course  information
         current_course_frame=LabelFrame(left_frame,bd=2,bg="white",relief=RIDGE,text="Course Information",font=("times new roman",12,"bold"))
         current_course_frame.place(x=5,y=180,width=656,height=120)
        
        #department
         dep_label=Label(current_course_frame,text="Department",font=("times new roman",12,"bold"),bg="white")
         dep_label.grid(row=0,column=0,padx=10,sticky=W)

         dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),state="read only")
         dep_combo["values"]=("Select Department","Computer","IT","Civil","Mechanical")
         dep_combo.current(0)
         dep_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

         #courses
         course_label=Label(current_course_frame,text="Course",font=("times new roman",12,"bold"),bg="white")
         course_label.grid(row=0,column=2,padx=20,sticky=W)

         course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),state="read only")
         course_combo["values"]=("Select Course","FE","SE","OOPS","OS")
         course_combo.current(0)
         course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

         #Year
         year_label=Label(current_course_frame,text="Year",font=("times new roman",12,"bold"),bg="white")
         year_label.grid(row=1,column=0,padx=10,sticky=W)

         year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",12,"bold"),state="read only")
         year_combo["values"]=("Select Year","2021","2022","2023","2024","2025")
         year_combo.current(0)
         year_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)

         #semester
         semester_label=Label(current_course_frame,text="Semester",font=("times new roman",12,"bold"),bg="white")
         semester_label.grid(row=1,column=2,padx=20,sticky=W)

         semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_sem,font=("times new roman",12,"bold"),state="read only")
         semester_combo["values"]=("Select Semester","1","2","3","4","5","6","7","8")
         semester_combo.current(0)
         semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)


        #class student   information
         class_student_frame=LabelFrame(left_frame,bd=2,bg="white",relief=RIDGE,text="STUDENT INFORMATION",font=("times new roman",12,"bold"))
         class_student_frame.place(x=5,y=310,width=656,height=300)
         

            #student id
         studentID_label=Label(class_student_frame,text="StudentID",font=("times new roman",12,"bold"),bg="white")
         studentID_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

         studentId_entry=ttk.Entry(class_student_frame,textvariable=self.var_id,width=20,font=("times new roman",12,"bold"),state="read only")
         studentId_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

            #student name
         studentID_label=Label(class_student_frame,text="Student Name:",font=("times new roman",12,"bold"),bg="white")
         studentID_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

         studentId_entry=ttk.Entry(class_student_frame,textvariable=self.var_name,width=20,font=("times new roman",12,"bold"),state="read only")
         studentId_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

            #class division
         studentID_label=Label(class_student_frame,text="Class Division:",font=("times new roman",12,"bold"),bg="white")
         studentID_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

#studentId_entry=ttk.Entry(class_student_frame,textvariable=self.var_div,width=20,font=("times new roman",12,"bold"),state="read only")
#         studentId_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

         div_combo=ttk.Combobox(class_student_frame,textvariable=self.var_div,font=("times new roman",12,"bold"),state="read only",width=18)
         div_combo["values"]=("A","B","C")
         div_combo.current(0)
         div_combo.grid(row=1,column=1,padx=10,pady=5,sticky=W)

            #sRoll NO
         roll_no_label=Label(class_student_frame,text="Roll NO:",font=("times new roman",12,"bold"),bg="white")
         roll_no_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

         roll_no_entry=ttk.Entry(class_student_frame,textvariable=self.var_roll_no,width=20,font=("times new roman",12,"bold"),state="read only")
         roll_no_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

            #gender
         gender_label=Label(class_student_frame,text="Gender",font=("times new roman",12,"bold"),bg="white")
         gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

         gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=("times new roman",12,"bold"),state="read only",width=18)
         gender_combo["values"]=("Male","Female","Other")
         gender_combo.current(0)
         gender_combo.grid(row=2,column=1,padx=10,pady=5,sticky=W)


                #DOB
         dob_label=Label(class_student_frame,text="DOB:",font=("times new roman",12,"bold"),bg="white")
         dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

         dob_entry=ttk.Entry(class_student_frame,textvariable=self.var_dob,width=20,font=("times new roman",12,"bold"),state="read only")
         dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)


            #email
         email_label=Label(class_student_frame,text="Email:",font=("times new roman",12,"bold"),bg="white")
         email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)
         email_entry=ttk.Entry(class_student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"),state="read only")
         email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

            #Phone number
         number_p_label=Label(class_student_frame,text="Phone No:",font=("times new roman",12,"bold"),bg="white")
         number_p_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)
         number_p_entry=ttk.Entry(class_student_frame,textvariable=self.var_phone,width=20,font=("times new roman",12,"bold"),state="read only")
         number_p_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)


            #Address
         address_label=Label(class_student_frame,text="Address:",font=("times new roman",12,"bold"),bg="white")
         address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)
         address_entry=ttk.Entry(class_student_frame,textvariable=self.var_address,width=20,font=("times new roman",12,"bold"),state="read only")
         address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

            #Teacher name
         teachar_label=Label(class_student_frame,text="Teacher Name:",font=("times new roman",12,"bold"),bg="white")
         teachar_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)
         teachar_entry=ttk.Entry(class_student_frame,textvariable=self.var_teacher,width=20,font=("times new roman",12,"bold"),state="read only")
         teachar_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)


         #radio button
         # Radio button variable
         self.var_radio1 = StringVar()

         # Radio Buttons
         radiobtn1 = ttk.Radiobutton(class_student_frame,  variable=self.var_radio1,text="Take a photo sample", value="Yes")
         radiobtn1.grid(row=7, column=0, padx=10, pady=5, sticky="w")

         radiobtn2 = ttk.Radiobutton(class_student_frame, variable=self.var_radio1, text="No photo sample", value="No")
         radiobtn2.grid(row=7, column=1, padx=10, pady=5, sticky="w")

         #bubtton frame
         btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
         btn_frame.place(x=0,y=202,width=652,height=35)


         #save button

         save_btn=Button(btn_frame,text="Save",command=self.add_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
         save_btn.grid(row=0,column=0)

         update_btn=Button(btn_frame,text="Update",command=self.delete_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
         update_btn.grid(row=0,column=1)

         delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
         delete_btn.grid(row=0,column=2)

         reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
         reset_btn.grid(row=0,column=3)


          #button frame
         btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
         btn_frame1.place(x=0,y=236,width=652,height=35)

         take_pic_btn=Button(btn_frame1,command=self.generate_dataset,text="Take Photo Sample",width=36,font=("times new roman",12,"bold"),bg="blue",fg="white")
         take_pic_btn.grid(row=0,column=0)

         update_pic__btn=Button(btn_frame1,text="Update Photo Sample",width=36,font=("times new roman",12,"bold"),bg="blue",fg="white")
         update_pic__btn.grid(row=0,column=1)



        #right label frame
         right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
         right_frame.place(x=690,y=10,width=670,height=650)

         #right frame image
         img_right=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\student.jpg")
         img_right=img_right.resize((710,200),Image.Resampling.LANCZOS)
         self.photoimg_right=ImageTk.PhotoImage(img_right)

         f_lbl_1=Label(right_frame,image=self.photoimg_right)
         f_lbl_1.place(x=5,y=0,width=710,height=200)


         ######search system## 

         search_frame=LabelFrame(right_frame,bd=2,bg="white",relief=RIDGE,text="Seach System",font=("times new roman",12,"bold"))
         search_frame.place(x=5,y=170,width=656,height=70)


         search_label=Label(search_frame,text="Seacrh By",font=("times new roman",12,"bold"),bg="red",fg="white")
         search_label.grid(row=0,column=0,padx=5,pady=4,sticky=W)

         search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),state="read only",width=15)
         search_combo["values"]=("Select","Roll_No","Phone_No")
         search_combo.current(0)
         search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)



         search_entry=ttk.Entry(search_frame,width=15,font=("times new roman",12,"bold"))
         search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)


         search_btn=Button(search_frame,text="Search",width=12,font=("times new roman",12,"bold"),bg="blue",fg="white")
         search_btn.grid(row=0,column=3,padx=8)

         show_btn=Button(search_frame,text="Show All",width=12,font=("times new roman",12,"bold"),bg="blue",fg="white")
         show_btn.grid(row=0,column=4,padx=4)


         #table frame
         table_frame=Frame(right_frame,bd=2,bg="white",relief=RIDGE)
         table_frame.place(x=5,y=260,width=656,height=350)

         #scroll bar ###

         scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
         scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

         self.student_table=ttk.Treeview(table_frame,column=("dep","course","year","sem","id","name","Division","roll_no","gender","dob","email","phone","address","teacher","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
         scroll_x.pack(side=BOTTOM,fill=X)
         scroll_y.pack(side=RIGHT,fill=Y)

         scroll_x.config(command=self.student_table.xview)
         scroll_y.config(command=self.student_table.yview)


         self.student_table.heading("dep",text="Department")
         self.student_table.heading("course",text="Course")
         self.student_table.heading("year",text="Year")
         self.student_table.heading("sem",text="Semester")
         self.student_table.heading("id",text="StudentID") 
         self.student_table.heading("name",text="Student Name")
         self.student_table.heading("Division",text="Class Division")
         self.student_table.heading("roll_no",text="Roll No")
         self.student_table.heading("gender",text="Gender") 
         self.student_table.heading("dob",text="DOB")
         self.student_table.heading("email",text="Email")
         self.student_table.heading("phone",text="Phone No")
         self.student_table.heading("address",text="Address")
         self.student_table.heading("teacher",text="Teacher Name")
         self.student_table.heading("photo",text="Photo")
         self.student_table["show"]="headings"


         self.student_table.column("dep",width=100)
         self.student_table.column("course",width=100)
         self.student_table.column("year",width=100)
         self.student_table.column("sem",width=100)
         self.student_table.column("id",width=100)
         self.student_table.column("name",width=100)
         self.student_table.column("Division",width=100)
         self.student_table.column("roll_no",width=100)
         self.student_table.column("gender",width=100)
         self.student_table.column("dob",width=100)
         self.student_table.column("email",width=100)         
         self.student_table.column("phone",width=100)
         self.student_table.column("address",width=100)
         self.student_table.column("teacher",width=100)
         self.student_table.column("photo",width=100)
         
         




         self.student_table.pack(fill=BOTH,expand=1)
         self.student_table.bind("<ButtonRelease-1>",self.get_cursor)
         self.fetch_data()




      ###################function declear #####################

   def add_data(self):
         if self.var_dep.get()=="Select Department" or self.var_name.get()=="" or  self.var_id.get()=="": 
               messagebox.showerror("Error","All field are required",parent=self.root)

         else:
               try:
                  conn=mysql.connector.connect(host="localhost",username="root",password="Asimrock9919@",database="face_recongnization")
                  my_cursor=conn.cursor()
                  my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                                  self.var_dep.get(),
                                                                                                                  self.var_course.get(),
                                                                                                                  self.var_year.get(),
                                                                                                                  self.var_sem.get(),
                                                                                                                  
                                                                                                                  self.var_id.get(),
                                                                                                                  self.var_name.get(),
                                                                                                                  self.var_div.get(),
                                                                                                                  self.var_roll_no.get(),


                                                                                                                  self.var_gender.get(),
                                                                                                                  self.var_dob.get(),
                                                                                                                  self.var_email.get(),
                                                                                                                  self.var_phone.get(),
                                                                                                                  
                                                                                                                  self.var_address.get(),
                                                                                                                  self.var_teacher.get(),                                                                                                 
                                                                                                                  self.var_radio1.get(),
                                                                                                         
                                                                                                               ))
                  conn.commit()
                  self.fetch_data()
                  conn.close()
                  messagebox.showinfo("Success","Student details has been added",parent=self.root)
               except Exception as es:
                  messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)
                


                #=============fecth data==================#
   def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Asimrock9919@",database="face_recongnization")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()
    #    else:
      #      messagebox.showerror("Error","No data found",parent=self.root)


#==============get cursor=================#
   def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if not data:
         return
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_sem.set(data[3])
        self.var_id.set(data[4])
        self.var_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll_no.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])
         

   #============update function=================#
   
   def update_data(self):
      if self.var_dep.get() == "Select Department" or self.var_name.get() == "" or self.var_id.get() == "":
         messagebox.showerror("Error", "All fields are required", parent=self.root)
      else:
         try:
               update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
               if update > 0:
                  conn = mysql.connector.connect(
                     host="localhost",
                     username="root",
                     password="Asimrock9919@",
                     database="face_recongnization"
                  )
                  my_cursor = conn.cursor()

                  my_cursor.execute("""
                     UPDATE student SET 
                           dep=%s,
                           course=%s,
                           year=%s,
                           sem=%s,
                           name=%s,
                           Division=%s, 
                           roll_no=%s,
                           gender=%s,
                           dob=%s,
                           email=%s,
                           phone=%s,
                           address=%s,
                           teacher=%s,
                           photoSample=%s
                     WHERE id=%s
                  """, (
                     self.var_dep.get(),
                     self.var_course.get(),
                     self.var_year.get(),
                     self.var_sem.get(),
                     self.var_name.get(),
                     self.var_div.get(),
                     self.var_roll_no.get(),
                     self.var_gender.get(),
                     self.var_dob.get(),
                     self.var_email.get(),
                     self.var_phone.get(),
                     self.var_address.get(),
                     self.var_teacher.get(),
                     self.var_radio1.get(),  # photoSample
                     self.var_id.get()       # used in WHERE clause
                  ))

                  conn.commit()
                  self.fetch_data()
                  conn.close()
                  messagebox.showinfo("Success", "Student details have been updated", parent=self.root)
               else:
                  return

         except Exception as es:
               messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


                                                                                                                  
   #delet function=====#
   def delete_data(self):
      if self.var_id.get() == "":
         messagebox.showerror("Error", "Student ID must be required", parent=self.root)
      else:
         try:
            delete = messagebox.askyesno("Delete", "Do you want to delete this student details?", parent=self.root)
            if delete > 0:
               conn = mysql.connector.connect(
                  host="localhost",
                  username="root",
                  password="Asimrock9919@",
                  database="face_recongnization"
               )
               my_cursor = conn.cursor()
               sql = "DELETE FROM student WHERE id=%s"
               val = (self.var_id.get(),)
               my_cursor.execute(sql, val)

               conn.commit()
               self.fetch_data()
               conn.close()
               messagebox.showinfo("Delete", "Student details have been deleted successfully", parent=self.root)
            else:
               return

         except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
                                                                                                                                                                                                                                                                                                                                                                            
        
#======reset==========#
   def reset_data(self):
       self.var_dep.set("Select Department")
       self.var_course.set("Select Course")
       self.var_year.set("Select Year")
       self.var_sem.set("Select Semester")
       self.var_id.set("")
       self.var_name.set("") 
       self.var_div.set("")
       self.var_roll_no.set("")
       self.var_gender.set("")
       self.var_dob.set("")
       self.var_email.set("")
       self.var_phone.set("")
       self.var_address.set("")
       self.var_teacher.set("")
       self.var_radio1.set("")
      
#=========generate dataset phtot sample============#
   def generate_dataset(self):
      if self.var_dep.get() == "Select Department" or self.var_name.get() == "" or self.var_id.get() == "":
         messagebox.showerror("Error", "All fields are required", parent=self.root)
      else:
         try:
            conn = mysql.connector.connect(
               host="localhost",
               username="root",
               password="Asimrock9919@",
               database="face_recongnization"
            )
            my_cursor = conn.cursor()
            my_cursor.execute("select * from student")
            myresult = my_cursor.fetchall()

            id = 0
            for i in myresult:
               id += 1

            my_cursor.execute("""
                     UPDATE student SET 
                           dep=%s,
                           course=%s,
                           year=%s,
                           sem=%s,
                           name=%s,
                           Division=%s,
                           roll_no=%s,
                           gender=%s,
                           dob=%s,
                           email=%s,
                           phone=%s,
                           address=%s,
                           teacher=%s,
                           photoSample=%s
                     WHERE id=%s
                  """, (
                     self.var_dep.get(),
                     self.var_course.get(),
                     self.var_year.get(),
                     self.var_sem.get(),
                     self.var_name.get(),
                     self.var_div.get(),
                     self.var_roll_no.get(),
                     self.var_gender.get(),
                     self.var_dob.get(),
                     self.var_email.get(),
                     self.var_phone.get(),
                     self.var_address.get(),
                     self.var_teacher.get(),
                     self.var_radio1.get(),  # photoSample
                     self.var_id.get()==id+1       # used in WHERE clause
                  ))

            conn.commit()
            self.fetch_data()
            conn.close()

            #=====load predefined data on face frontals from opencv=====#
            face_classifier=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
            def face_cropped(img):
                 gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                 faces=face_classifier.detectMultiScale(gray,1.3,5)
                 #scaling factor=1.3,minimum neighbour=5
                   #scaling factor is used to resize the image

                 for(x,y,w,h) in faces:
                     face_cropped=img[y:y+h,x:x+w]
                     return face_cropped  
                 
            
            cap=cv2.VideoCapture(0)
            img_id=0
            while True:
                  ret, my_frame = cap.read()
                  if face_cropped(my_frame) is not None:
                     img_id += 1
                     face=cv2.resize(face_cropped(my_frame),(450,450))

                     face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                     file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
                     cv2.imwrite(file_name_path,face)
                     cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,0),2)
                     cv2.imshow("Cropped Face",face)

                  if cv2.waitKey(1)==13 or int(img_id)==100:
                     break
               
            cap.release()
            cv2.destroyAllWindows()   
            messagebox.showinfo("Result","Generating data sets completed",parent=self.root)
         except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
         
        
          
########## def add_data(self):
            

if __name__ == "__main__":
    root = Tk()
    app = Student(root)
    root.mainloop()