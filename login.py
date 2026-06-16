from tkinter import *
from tkinter import messagebox
from PIL import ImageTk
# tkinter module is module where all classes and modules are defined whihc helps us to create graphical user interface
#PIL is Python IMage Library to import and use images. ImageTK is class which will help to import jpg and jpeg images to code.

def login():
    if usernameEntry.get() == "" or passwordEntry.get() == "":
        messagebox.showerror("Error","Field cannot be Empty !")
    elif usernameEntry.get() == "Mohit" and passwordEntry.get() == '1234':
        messagebox.showinfo("Success","Welcome Mr. Mohit to the Portal!!")
        window.destroy()
        import sms
        
    else:
        messagebox.showerror("Error","PLease Enter the Correct Infornmation!")

window = Tk()

window.geometry('1500x700+0+0')

window.title("StudentEZ - Smart Student Assistant Manager")

window.resizable(False,False)

Bg = ImageTk.PhotoImage(file='bg.jpg')

Bglabel = Label(window,image=Bg)

Bglabel.place(x=0,y=0)

Loginframe = Frame(window,bg='white')
Loginframe.place(x=400,y=150)
logo = PhotoImage(file="logo1 copy.png")
LogoLabel = Label(Loginframe, image=logo)
LogoLabel.grid(row=0,column=0,columnspan=2,pady=10,padx=20)
userimage = PhotoImage(file='user.png')
usernameLabel = Label(Loginframe,image = userimage,text="Username",compound=LEFT
                    ,font=('times new roman',20,'bold'),bg='white')
usernameLabel.grid(row=1,column=0,pady=10,padx=20)

usernameEntry = Entry(Loginframe,font=('times new roman',20,'bold'),bg='white',bd=5,fg='royalblue')
usernameEntry.grid(row=1,column=1,pady=10,padx=20)

passwordimage = PhotoImage(file='padlock.png')
usernameLabel = Label(Loginframe,image = passwordimage,text="Password",compound=LEFT
                    ,font=('times new roman',20,'bold'),bg='white')
usernameLabel.grid(row=2,column=0,pady=10,padx=20)

passwordEntry = Entry(Loginframe,font=('times new roman',20,'bold'),bg='white',bd=5,fg='red')
passwordEntry.grid(row=2,column=1,pady=10,padx=20)

LoginButton = Button(Loginframe,text='Login',font=('Times new roman',15,'bold'),pady=5,width=15,
                    height=1,bg='cornflowerblue',fg='white',activebackground='navyblue',
                    activeforeground='white',cursor='hand2',command=login)
LoginButton.grid(row=3,column=0,columnspan = 2)

window.mainloop()
# mainloop function will simply keep your window on a loop so that we can see the backhground image continously on the interface of login