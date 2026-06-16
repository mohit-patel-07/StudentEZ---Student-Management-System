from tkinter import *
import time
import ttkthemes
from tkinter import ttk,messagebox
import pymysql

#Function Definitions all here:
count = 0
text = ''
def slider():
    global text,count
    if count == len(s):
        count = 0
        text= ''
    text = text + s[count]
    sliderLabel.config(text=text)
    count += 1
    sliderLabel.after(500,slider)

def clock():
    date = time.strftime('%d/%m/%Y')
    current_time = time.strftime('%H:%M:%S')
    datetimelabel.config(text=f'Date : {date} \nTime : {current_time}')
    datetimelabel.after(1000,clock)
    #To update after sometime

def toplevel_data():
    update_window = Toplevel()
    update_window.title("Update Student")
    update_window.grab_set()
    update_window.resizable(False,False)

    idLabel = Label(update_window,text="ID",font=('times new roman',20,'bold'))
    idLabel.grid(row=0,column=0,padx=30,pady=15,sticky=W)
    idEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    idEntry.grid(row=0,column=1,pady=15,padx=10)

    nameLabel = Label(update_window,text="Name",font=('times new roman',20,'bold'))
    nameLabel.grid(row=1,column=0,padx=30,pady=15,sticky=W)
    nameEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    nameEntry.grid(row=1,column=1,pady=15,padx=10)

    departmentLabel = Label(update_window,text="Department",font=('times new roman',20,'bold'))
    departmentLabel.grid(row=2,column=0,padx=30,pady=15,sticky=W)
    departmentEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    departmentEntry.grid(row=2,column=1,pady=15,padx=10)
    phoneLabel = Label(update_window,text="Phone",font=('times new roman',20,'bold'))
    phoneLabel.grid(row=3,column=0,padx=30,pady=15,sticky=W)
    phoneEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    phoneEntry.grid(row=3,column=1,pady=15,padx=10)
    sexLabel = Label(update_window,text="Sex",font=('times new roman',20,'bold'))
    sexLabel.grid(row=4,column=0,padx=30,pady=15,sticky=W)
    sexEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    sexEntry.grid(row=4,column=1,pady=15,padx=10)
    cgpaLabel = Label(update_window,text="CGPA Scored",font=('times new roman',20,'bold'))
    cgpaLabel.grid(row=5,column=0,padx=30,pady=15,sticky=W)
    cgpaEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    cgpaEntry.grid(row=5,column=1,pady=15,padx=10)

    update_student=ttk.Button(update_window,text="UPDATE STUDENT")
    update_student.grid(row=6,columnspan=2,pady=15,padx=10)


def connect_database():
    def connect():
        global mycursor,con
        try:
            con = pymysql.connect(host=hostentry.get(),user = userentry.get(),password=passwordentry.get())
            mycursor = con.cursor()
        except:
            messagebox.showerror("Error","Invalid Credentials",parent=connectWindow)
            return
        try:
            query="create database studentmanagementsystem"
            mycursor.execute(query)
            query = "use studentmanagementsystem"
            mycursor.execute(query)
            query = "create table studentez( ID int not null primary key, Name varchar (50), Department varchar (20), Phone int (10) , Sex varchar(10), CGPA decimal(3,2))"
            mycursor.execute(query)
        except :
            query = 'use studentmanagementsystem'
            mycursor.execute(query)
        messagebox.showinfo("Success","Database Connection is Successful!",parent=connectWindow)
        connectWindow.destroy()
        addstudent.config(state=NORMAL)
        searchstudent.config(state=NORMAL)
        deletestudent.config(state=NORMAL)
        updatestudent.config(state=NORMAL)
        showstudent.config(state=NORMAL)
        exportstudent.config(state=NORMAL)
        addstudent.config(state=NORMAL)

    connectWindow = Toplevel()
    connectWindow.grab_set()
    connectWindow.geometry('420x250+730+230')
    connectWindow.title("Database Connection")
    connectWindow.resizable(False,False)

    hostnamelabel = Label(connectWindow,text="Host Name",font=('arial',15,'bold'))
    hostnamelabel.grid(row=0,column=0,padx=20)
    hostentry = Entry(connectWindow,font=('times new roman',12,'bold'),bd=2)
    hostentry.grid(row=0,column=1,padx=40,pady=20)

    usernamelabel = Label(connectWindow,text="User Name",font=('arial',15,'bold'))
    usernamelabel.grid(row=1,column=0,padx=20)
    userentry = Entry(connectWindow,font=('times new roman',12,'bold'),bd=2)
    userentry.grid(row=1,column=1,padx=40,pady=20)

    passwordnamelabel = Label(connectWindow,text="Password",font=('arial',15,'bold'))
    passwordnamelabel.grid(row=2,column=0,padx=20)
    passwordentry = Entry(connectWindow,font=('times new roman',12,'bold'),bd=2)
    passwordentry.grid(row=2,column=1,padx=40,pady=20)

    connectButton = ttk.Button(connectWindow,text="CONNECT",command=connect)
    connectButton.grid(row=3,column=0,columnspan=2)

def delete_student():
    indexing = studenttable.focus()
    print(indexing)
    content = studenttable.item(indexing)
    content_id = content['values'][0]
    query = 'delete from studentez where id=%s'
    mycursor.execute(query,content_id)
    con.commit()
    messagebox.showinfo("Deleted",f"This {content_id} is deleted successfully !")
    query = 'select * from studentez'
    mycursor.execute(query)
    fetch_data = mycursor.fetchall()
    studenttable.delete(*studenttable.get_children())
    for data in fetch_data:
        studenttable.insert("",END,values=data)

def show_student():
    query = 'select * from studentez'
    mycursor.execute(query)
    fetch_data = mycursor.fetchall()
    for data in fetch_data:
        studenttable.insert("",END,values=data)

def search_student():
    def search_data():
        query = "select * from studentez where id = %s or name=%s or phone=%s or department=%s or sex=%s or cgpa=%s"
        values_search = (idEntry.get(),nameEntry.get(),phoneEntry.get(),departmentEntry.get(),sexEntry.get(),cgpaEntry.get())
        mycursor.execute(query,values_search)
        studenttable.delete(*studenttable.get_children())
        fetch_data = mycursor.fetchall()
        studenttable.delete(*studenttable.get_children())
        for data in fetch_data:
            studenttable.insert('',END,values=data)


    search_window = Toplevel()
    search_window.title("Search Student")
    search_window.grab_set()
    search_window.resizable(False,False)

    idLabel = Label(search_window,text="ID",font=('times new roman',20,'bold'))
    idLabel.grid(row=0,column=0,padx=30,pady=15,sticky=W)
    idEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    idEntry.grid(row=0,column=1,pady=15,padx=10)

    nameLabel = Label(search_window,text="Name",font=('times new roman',20,'bold'))
    nameLabel.grid(row=1,column=0,padx=30,pady=15,sticky=W)
    nameEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    nameEntry.grid(row=1,column=1,pady=15,padx=10)

    departmentLabel = Label(search_window,text="Department",font=('times new roman',20,'bold'))
    departmentLabel.grid(row=2,column=0,padx=30,pady=15,sticky=W)
    departmentEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    departmentEntry.grid(row=2,column=1,pady=15,padx=10)
    phoneLabel = Label(search_window,text="Phone",font=('times new roman',20,'bold'))
    phoneLabel.grid(row=3,column=0,padx=30,pady=15,sticky=W)
    phoneEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    phoneEntry.grid(row=3,column=1,pady=15,padx=10)
    sexLabel = Label(search_window,text="Sex",font=('times new roman',20,'bold'))
    sexLabel.grid(row=4,column=0,padx=30,pady=15,sticky=W)
    sexEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    sexEntry.grid(row=4,column=1,pady=15,padx=10)
    cgpaLabel = Label(search_window,text="CGPA Scored",font=('times new roman',20,'bold'))
    cgpaLabel.grid(row=5,column=0,padx=30,pady=15,sticky=W)
    cgpaEntry = Entry(search_window,font=('roman',15,'bold'),width=24)
    cgpaEntry.grid(row=5,column=1,pady=15,padx=10)

    search_student=ttk.Button(search_window,text="SEARCH STUDENT",command=search_data)
    search_student.grid(row=6,columnspan=2,pady=15,padx=10)

def update_student():
    def update_data():
        query = "update studentez set name = %s, department = %s, phone=%s, sex = %s, cgpa = %s where id=%s"
        values_update = (nameEntry.get(),departmentEntry.get(),phoneEntry.get(),sexEntry.get(),cgpaEntry.get(),idEntry.get())
        mycursor.execute(query,values_update)
        con.commit()
        messagebox.showinfo("Success",f"ID {idEntry.get()} is modified successfully !",parent=update_window)
        update_window.destroy()
        show_student()

    update_window = Toplevel()
    update_window.title("Update Student")
    update_window.grab_set()
    update_window.resizable(False,False)

    idLabel = Label(update_window,text="ID",font=('times new roman',20,'bold'))
    idLabel.grid(row=0,column=0,padx=30,pady=15,sticky=W)
    idEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    idEntry.grid(row=0,column=1,pady=15,padx=10)

    nameLabel = Label(update_window,text="Name",font=('times new roman',20,'bold'))
    nameLabel.grid(row=1,column=0,padx=30,pady=15,sticky=W)
    nameEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    nameEntry.grid(row=1,column=1,pady=15,padx=10)

    departmentLabel = Label(update_window,text="Department",font=('times new roman',20,'bold'))
    departmentLabel.grid(row=2,column=0,padx=30,pady=15,sticky=W)
    departmentEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    departmentEntry.grid(row=2,column=1,pady=15,padx=10)
    phoneLabel = Label(update_window,text="Phone",font=('times new roman',20,'bold'))
    phoneLabel.grid(row=3,column=0,padx=30,pady=15,sticky=W)
    phoneEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    phoneEntry.grid(row=3,column=1,pady=15,padx=10)
    sexLabel = Label(update_window,text="Sex",font=('times new roman',20,'bold'))
    sexLabel.grid(row=4,column=0,padx=30,pady=15,sticky=W)
    sexEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    sexEntry.grid(row=4,column=1,pady=15,padx=10)
    cgpaLabel = Label(update_window,text="CGPA Scored",font=('times new roman',20,'bold'))
    cgpaLabel.grid(row=5,column=0,padx=30,pady=15,sticky=W)
    cgpaEntry = Entry(update_window,font=('roman',15,'bold'),width=24)
    cgpaEntry.grid(row=5,column=1,pady=15,padx=10)

    update_student=ttk.Button(update_window,text="UPDATE STUDENT",command=update_data)
    update_student.grid(row=6,columnspan=2,pady=15,padx=10)

    indexing = studenttable.focus()
    content = studenttable.item(indexing)
    listdata = content['values']
    idEntry.insert(0,listdata[0])
    nameEntry.insert(1,listdata[1])
    departmentEntry.insert(2,listdata[2])
    phoneEntry.insert(3,listdata[3])
    sexEntry.insert(4,listdata[4])
    cgpaEntry.insert(5,listdata[5])


def add_student():
    def add_data():
        if idEntry.get()=='' or nameEntry.get()=='' or phoneEntry.get()=='' or departmentEntry.get()=='' or sexEntry.get()=="" or cgpaEntry.get()=='':
            messagebox.showerror("Error","All fields are Required !",parent=add_window)
        else:  
            query='INSERT INTO studentez VALUES (%s,%s,%s,%s,%s,%s)'
            values = (idEntry.get(),nameEntry.get(),departmentEntry.get(),phoneEntry.get(),sexEntry.get(),cgpaEntry.get())
            mycursor.execute(query, values)
            con.commit()
            result = messagebox.askyesno("Confirm",'Data added Succesfully, Do You want to clean the form?',parent=add_window)
            if result:
                idEntry.delete(0,END)
                nameEntry.delete(0,END)
                departmentEntry.delete(0,END)
                phoneEntry.delete(0,END)
                sexEntry.delete(0,END)
                cgpaEntry.delete(0,END)
            else:
                pass
            
        query = 'select * from studentez'
        mycursor.execute(query)
        fetch_data = mycursor.fetchall()
        studenttable.delete(*studenttable.get_children())
        for data in fetch_data:
            data_list = list(data)
            studenttable.insert('',END,values=data_list)

    add_window = Toplevel()
    add_window.grab_set()
    add_window.resizable(False,False)
    idLabel = Label(add_window,text="ID",font=('times new roman',20,'bold'))
    idLabel.grid(row=0,column=0,padx=30,pady=15,sticky=W)
    idEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    idEntry.grid(row=0,column=1,pady=15,padx=10)

    nameLabel = Label(add_window,text="Name",font=('times new roman',20,'bold'))
    nameLabel.grid(row=1,column=0,padx=30,pady=15,sticky=W)
    nameEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    nameEntry.grid(row=1,column=1,pady=15,padx=10)

    departmentLabel = Label(add_window,text="Department",font=('times new roman',20,'bold'))
    departmentLabel.grid(row=2,column=0,padx=30,pady=15,sticky=W)
    departmentEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    departmentEntry.grid(row=2,column=1,pady=15,padx=10)

    phoneLabel = Label(add_window,text="Phone",font=('times new roman',20,'bold'))
    phoneLabel.grid(row=3,column=0,padx=30,pady=15,sticky=W)
    phoneEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    phoneEntry.grid(row=3,column=1,pady=15,padx=10)

    sexLabel = Label(add_window,text="Sex",font=('times new roman',20,'bold'))
    sexLabel.grid(row=4,column=0,padx=30,pady=15,sticky=W)
    sexEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    sexEntry.grid(row=4,column=1,pady=15,padx=10)

    cgpaLabel = Label(add_window,text="CGPA Scored",font=('times new roman',20,'bold'))
    cgpaLabel.grid(row=5,column=0,padx=30,pady=15,sticky=W)
    cgpaEntry = Entry(add_window,font=('roman',15,'bold'),width=24)
    cgpaEntry.grid(row=5,column=1,pady=15,padx=10)

    add_student=ttk.Button(add_window,text="ADD STUDENT",command=add_data)
    add_student.grid(row=6,columnspan=2,pady=15,padx=10)


#GUI here:
root = ttkthemes.ThemedTk()

root.get_themes()

root.set_theme('radiance')

root.geometry('1174x680+150+0')

root.title("StudentEZ - Smart Student Assistant Manager")

root.resizable(False,False)

datetimelabel = ttk.Label(root,text= "Hello",font=("Times New Roman",18,'bold'))
datetimelabel.place(x=5,y=5)
clock()

s = "StudentEZ - Managing Students Made EZ"
sliderLabel = Label(root,text=s,font=("arial",25,'italic bold'),width = 40)
sliderLabel.place(x=220,y=10)
slider()

connectbutton = ttk.Button(root,text="Connect To Database",command=connect_database)
connectbutton.place(x=950,y=20)

leftframe = Frame(root)
leftframe.place(x=50,y=80,width=300,height=600)

logo_image = PhotoImage(file='logo_student.png')
logo_label = Label(leftframe,image=logo_image)
logo_label.grid(row=0,column=0)

addstudent = ttk.Button(leftframe,text="Add Student",width=25, state=DISABLED,command=add_student)
addstudent.grid(row=1,column=0,pady=20)

searchstudent = ttk.Button(leftframe,text="Search Student",width=25, state=DISABLED,command=search_student)
searchstudent.grid(row=2,column=0,pady=20)

deletestudent = ttk.Button(leftframe,text="Delete Student",width=25, state=DISABLED,command=delete_student)
deletestudent.grid(row=3,column=0,pady=20)

updatestudent = ttk.Button(leftframe,text="Update Student",width=25, state=DISABLED,command=update_student)
updatestudent.grid(row=4,column=0,pady=20)

showstudent = ttk.Button(leftframe,text="Show Student",width=25, state=DISABLED,command=show_student)
showstudent.grid(row=5,column=0,pady=20)

exportstudent = ttk.Button(leftframe,text="Export Data",width=25, state=DISABLED)
exportstudent.grid(row=6,column=0,pady=20)

exitstudent = ttk.Button(leftframe,text="Exit",width=25)
exitstudent.grid(row=7,column=0,pady=20)

rightframe = Frame(root)
rightframe.place(x=350,y=80,width=820,height=600)


scrollbarX = Scrollbar(rightframe,orient=HORIZONTAL)
scrollbarY = Scrollbar(rightframe,orient=VERTICAL)

scrollbarX.pack(side=BOTTOM,fill=X)
scrollbarY.pack(side=RIGHT,fill=Y)

studenttable = ttk.Treeview(rightframe,columns=('ID','Name','Department','Phone','Sex','CGPA')
                            ,xscrollcommand=scrollbarX.set, yscrollcommand=scrollbarY.set)
studenttable.pack(fill=BOTH,expand=1)

scrollbarX.config(command=studenttable.xview)
scrollbarY.config(command=studenttable.yview)

studenttable.heading('ID',text="ID")
studenttable.heading('Name',text="Name")
studenttable.heading('Department',text="Department")
studenttable.heading('Phone',text="Phone")
studenttable.heading('Sex',text="Sex")
studenttable.heading('CGPA',text="CGPA")
studenttable.config(show='headings')

studenttable.column("ID",width=50,anchor=CENTER)
studenttable.column("Name",width=200,anchor=CENTER)
studenttable.column("Department",width=90,anchor=CENTER)
studenttable.column("Phone",width=150,anchor=CENTER)
studenttable.column("Sex",width=100,anchor=CENTER)
studenttable.column("CGPA",width=75,anchor=CENTER)

style = ttk.Style()

style.configure("Treeview",rowheight=30)

root.mainloop()