from tkinter import *
from PIL import Image, ImageTk

root = Tk()   #Tk=tool kit
root.title('Whatsapp')
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
ico = Image.open(os.path.join(base_dir, 'download.jpg'))
photo = ImageTk.PhotoImage(ico)
root.wm_iconphoto(False,photo)


def green_btn():
    print('I am Manjunath')
def orange_btn():
    print('I want to become a devops eng')
def purple_btn():
    print('I am a beginner')
def yellow_btn():
    print('I will become succeeded in my life fs!!')



Button(root,text='Submit',command=green_btn,bg='green',activeforeground='pink',fg='white',activebackground='brown',width=20,height=4,font=('arabic,20,bold')).grid(row=0, column=0)
Button(root,text='Login',command=orange_btn,bg='orange',activeforeground='pink',fg='white',activebackground='brown',width=20,height=4,font=('arabic,20,bold')).grid(row=0, column=1)
Button(root,text='Register',command=purple_btn,bg='purple',activeforeground='pink',fg='white',activebackground='brown',width=20,height=4,font=('batang,20,bold')).grid(row=1, column=0)
Button(root,text='Clear',command=yellow_btn,bg='yellow',activeforeground='pink',fg='white',activebackground='brown',width=20,height=4,font=('times,20,bold')).grid(row=1, column=1)

root.mainloop()
