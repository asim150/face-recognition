from tkinter import*  #use to create gui
from tkinter import  ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

mydata = []
import os
import csv
from  tkinter  import filedialog





class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1540x1000+0+0")

        self.root.title("face recongnisation system")

        #=====text variables====#
        self.var_attend_id=StringVar()
        self.var_roll=StringVar()
        self.var_name=StringVar()
        self.var_department=StringVar()
        self.var_time=StringVar()
        self.var_date=StringVar()
        self.var_attendance_status=StringVar()
       



         #========images===================

        img1 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\natire3.jpg")
        img1 = img1.resize((800, 200), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=0, width=800, height=200)

        # Third image
        img2 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\nature1.jpg")
        img2 = img2.resize((800, 200), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=800, y=0, width=800, height=200)



        
        # Background image
        img3 = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\ng3.jpg")
        img3 = img3.resize((1700, 850), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=200, width=1700, height=850)

        
        #==Adding label over background image
        title_lbl = Label(bg_img, text="SMART ATTENDANCE ", font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1430, height=45)
       
        #============main frame
        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=30,y=50,width=1480,height=900)

        
        #=====left label frame
        left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Attendance Details",font=("times new roman",12,"bold"))
        left_frame.place(x=10,y=10,width=670,height=650)

        img_left=Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\up3.jpg")
        img_left=img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl1=Label(left_frame,image=self.photoimg_left)
        f_lbl1.place(x=0,y=0,width=720,height=130)

        left_main_frame=Frame(left_frame,bd=2,relief=RIDGE,bg="white")
        left_main_frame.place(x=0,y=135,width=666,height=400)

        #====label and entry
        #====attendance id
        attendance_label=Label(left_main_frame,text="AttendanceId:",font=("times new roman",12,"bold"),bg="white")
        attendance_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        self.var_attend_id=StringVar()
        attendanceId_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_attend_id,font=("times new roman",12,"bold"),state="read only")
        attendanceId_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #roll
        rollNo_label=Label(left_main_frame,text="Roll:",font=("times new roman",12,"bold"),bg="white")
        rollNo_label.grid(row=0,column=2,padx=4,pady=8)

        self.var_roll=StringVar()
        rollNo_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_roll,font=("times new roman",12,"bold"),state="read only")
        rollNo_entry.grid(row=0,column=3,pady=8)

        # name
        name_label=Label(left_main_frame,text="Name:",font=("times new roman",12,"bold"),bg="white")
        name_label.grid(row=1,column=0 )

        name_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_name,font=("times new roman",12,"bold"),state="read only") 
        name_entry.grid(row=1,column=1,pady=8)

        #department
        department_label=Label(left_main_frame,text="Department:",font=("times new roman",12,"bold"),bg="white")
        department_label.grid(row=1,column=2 )

        atte_department_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_department,font=("times new roman",12,"bold"),state="read only")
        atte_department_entry.grid(row=1,column=3,pady=8)


        #time
        time_label=Label(left_main_frame,text="Time:",font=("times new roman",12,"bold"),bg="white")
        time_label.grid(row=2,column=0)

        time_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_time,font=("times new roman",12,"bold"),state="read only")
        time_entry.grid(row=2,column=1,pady=8)

        #date
        date_label=Label(left_main_frame,text="Date:",font=("times new roman",12,"bold"),bg="white")
        date_label.grid(row=2,column=2)

        date_entry=ttk.Entry(left_main_frame,width=20,textvariable=self.var_date,font=("times new roman",12,"bold"),state="read only")

        date_entry.grid(row=2,column=3,pady=8)

        #Attendance
        attendance_label=Label(left_main_frame,text="Attendance Status:",font=("times new roman",12,"bold"),bg="white")
        attendance_label.grid(row=3,column=0)

        self.atten_status_combo=ttk.Combobox(left_main_frame,font=("times new roman",12,"bold"),width=18,textvariable=self.var_attendance_status,state="readonly")
        self.atten_status_combo["values"]=("Status","Present","Absent")
        self.atten_status_combo.grid(row=3,column=1,pady=8)
        self.atten_status_combo.current(0)
            
         
        #button frame
        #bubtton frame
        btn_frame=Frame(left_main_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0.5,y=361,width=660,height=35)


         #save button

        save_btn=Button(btn_frame,text="Import Csv",command=self.importCsv,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Export Csv",command=self.exportCsv,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Update",command=self.update_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=22,font=("times new roman",12,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)
   


        #======right label frame
        right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Attendance Details",font=("times new roman",12,"bold"))
        right_frame.place(x=690,y=10,width=670,height=650)

        table_frame=Frame(right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=5,width=656,height=526.8)


        #scroll bar
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.attendance_table=ttk.Treeview(table_frame,column=("id","roll","name","department","time","date","status"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
      
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)    

        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)
        
        self.attendance_table.heading("id",text="AttendanceId")
        self.attendance_table.heading("roll",text="Roll")       
        self.attendance_table.heading("name",text="Name")
        self.attendance_table.heading("department",text="Department")

        self.attendance_table.heading("time",text="Time")   
        self.attendance_table.heading("date",text="Date")   
        self.attendance_table.heading("status",text="Status")   
        self.attendance_table["show"]="headings"


        self.attendance_table.column("id",width=100)
        self.attendance_table.column("roll",width=100)
        self.attendance_table.column("name",width=100)
        self.attendance_table.column("department",width=100)    
        self.attendance_table.column("time",width=100)
        self.attendance_table.column("date",width=100)  
        self.attendance_table.column("status",width=100)
                

 

        self.attendance_table.pack(fill=BOTH,expand=1)
        self


    #======fetch data============================#
    def fetch_data(self,rows):
        self.attendance_table.delete(*self.attendance_table.get_children())
        for i in rows:
            self.attendance_table.insert("",END,values=i)
        
    
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvreader = csv.reader(myfile, delimiter=",")
            for row in csvreader:
                mydata.append(row)
            self.fetch_data(mydata)


#=======export=============#
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No data", "No data found to export",parent=self.root)
                return
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                csvwriter = csv.writer(myfile, delimiter=",")
                for row in mydata:
                    csvwriter.writerow(row)
                    messagebox.showinfo("Data Export", "Data exported to " + os.path.basename(fln)+"successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)



#=================get cursor==================#
    def get_cursor(self,event=""):
        cursor_row=self.attendance_table.focus()
        content=self.attendance_table.item(cursor_row)
        row=content["values"]

        self.var_attend_id.set(row[0])
        self.var_roll.set(row[1])
        self.var_name.set(row[2])
        self.var_department.set(row[3])
        self.var_time.set(row[4])
        self.var_date.set(row[5])
        self.var_attendance_status.set(row[6])


#=====reset_data=================#
    def reset_data(self):
        self.var_attend_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_department.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance_status.set("")


#=================update data=================#
    def update_data(self):
        if self.var_attend_id.get()=="" or self.var_roll.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Asimrock9919@",database="face_recongnization")
                my_cursor=conn.cursor()
                my_cursor.execute("update student set AttendanceStatus=%s where StudentId=%s",(self.var_attendance_status.get(),self.var_attend_id.get()))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Attendance updated successfully",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Error due to: {str(es)}",parent=self.root)


















if __name__ == "__main__":
    root = Tk()
    app = Attendance(root)
    root.mainloop()