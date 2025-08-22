from tkinter import *
window = Tk()
window.geometry("500x500")
window.resizable(0,0)
window.title("Tanay Rathore")


def homepage():
    frmHomepage=Frame(bg="red")
    frmHomepage.place(x=0,y=0,width=500,height=500)

    btmRegister=Button(frmHomepage,text="Register",bg="blue",command=Registerpage)
    btmRegister.place(x=150,y=150,width=100,height=40)


    btmLogin=Button(frmHomepage,text="Login",bg="Green")
    btmLogin.place(x=150,y=250,width=100,height=40)

def Registerpage():
    frmregisterpage=Frame(bg="blue")
    frmregisterpage.place(x=0,y=0,width=500,height=500)

    lblname=Label(frmregisterpage,text="Enter name",bg="green",fg="red",font=("Times New Roman",16))
    lblname.place(x=50,y=100,width=100,height=60)

    lblpass=Label(frmregisterpage,text="Enter Passward",bg="purple",fg="red",font=("Times New Roman",16))
    lblpass.place(x=330,y=100,width=150,height=60)

    lblemail=Label(frmregisterpage,text="Enter email",bg="pink",fg="red",font=("Times New Roman",16))
    lblemail.place(x=50,y=200,width=100,height=60)
    

    lblmobilenumber=Label(frmregisterpage,text="Enter mobile",bg="violet",fg="red",font=("Times New Roman",16))
    lblmobilenumber.place(x=330,y=200,width=100,height=60)

    lblsubmit=Label(frmregisterpage,text="Submit",bg="red",fg="yellow",font=("Times New Roman",16))
    lblsubmit.place(x=170,y=400,width=100,height=80)


    
    
    

    
    

homepage()
window.mainloop()

