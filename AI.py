from tkinter import *
import webview 

app = Tk()
app.geometry('1000x600+200+50')
app.title("RAKWAN Python")
app.configure(background="whitesmoke")

# ================= Functions =================

def facebook():
    webview.create_window(
        'Rakwan [Facebook]',
        'https://www.facebook.com',
        width=815,
        height=560,
        resizable=False
    )
    webview.start()

def whatsapp():
    webview.create_window(
        'Rakwan [WhatsApp]',
        'https://www.whatsapp.com',
        width=815,
        height=560,
        resizable=False
    )
    webview.start()

def telegram():
    webview.create_window(
        'Rakwan [Telegram]',
        'https://telegram.org',
        width=815,
        height=560,
        resizable=False
    )
    webview.start()

def instagram():
    webview.create_window(
        'Rakwan [Instagram]',
        'https://www.instagram.com',
        width=815,
        height=560,
        resizable=False
    )
    webview.start()

# ================= Title =================

title1 = Label(app , text="Social Application System",
               fg="black",
               font=("Courier",16))
title1.pack(fill=X)

logo = PhotoImage(file="images/logo.png")

pan = Label(app,image=logo,bg="whitesmoke")
pan.place(x=240,y=85,width=700,height=400)

title2 = Label(app , text="تطبيق مواقع تواصل اجتماعي",
               fg="black",bg="whitesmoke",
               font=("Courier",26,"bold")
               )
title2.place(x=290,y=520)

# ================= Sidebar =================

side = Frame(app, width=150, height=590,bg="white")
side.place(x=0,y=24)

# ================= Images =================

face = PhotoImage(file="images/face.png")
insta = PhotoImage(file="images/insta.png")
tele = PhotoImage(file="images/tele.png")
whats = PhotoImage(file="images/whats.png")

# ================= Buttons =================

B1 = Button(side,text="Facebook",
            image=face,
            compound=TOP,
            command=facebook)
B1.place(x=0,y=50)

B2 = Button(side,text="WhatsApp",
            image=whats,
            compound=TOP,
            command=whatsapp)
B2.place(x=0,y=170)

B3 = Button(side,text="Telegram",
            image=tele,
            compound=TOP,
            command=telegram)
B3.place(x=0,y=290)

B4 = Button(side,text="Instagram",
            image=insta,
            compound=TOP,
            command=instagram)
B4.place(x=0,y=420)

# تشغيل webview مرة واحدة فقط


app.mainloop()
