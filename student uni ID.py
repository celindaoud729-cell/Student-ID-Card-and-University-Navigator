import os
from tkinter import *
from tkinter import messagebox
import pyttsx3
import qrcode
import speech_recognition as sr
import webbrowser



engine=pyttsx3.init()
voices=engine.getProperty("voices")

def speak(text):
    engine.say(text)
    engine.runAndWait()

def tackCommend():
    commends=sr.Recognizer()
    with sr.Microphone() as mic:
        commends.adjust_for_ambient_noise(mic,duration=0.2)
        print("listing.....")
        audio=commends.listen(mic)
        try:
            query=commends.recognize_google(audio,language="en")
            print(f"you said:{query}")
            return query
        except:
            messagebox.showwarning("error ","I cant hear you")
            return ""
        
def getname():
    name=tackCommend()
    n1.insert(0,name)        

def getcollag():
    collag=tackCommend()
    c1.insert(0,collag)        
def getmajor():
    major=tackCommend()
    m1.insert(0,major)        
def getid():
    id=tackCommend()
    id1.insert(0,id)  

def save():
   file_name=e1.get()  
   name=n1.get()
   collag=c1.get() 
   major=m1.get()
   id=id1.get()  
   if not file_name:
       messagebox.showerror("error","please enter the name of file")
       return
   data=f"name student:{name}\n collage:{collag}\n major:{major}\n id of student:{id}"
   qr_code=qrcode.make(data)
   folder_name="tkinter"
   if not os.path.exists(folder_name):
      os.makedirs(folder_name)
   
   path=os.path.join(folder_name,f"{file_name}.jpg")
   qr_code.save(path)
   messagebox.showinfo("done,done successfully")

is_visible =False

def toggle_colleges():
    global is_visible
    if not is_visible:
         #على زاوية الواجهة مشان الإحداثيات اللي كتبناها ما تتغير frame مشان يطابق زاوية ال  
        my_frame.place(x=0,y=400)
        is_visible =True
    else:
        my_frame.place_forget()
        is_visible =False    
        
tk=Tk()

tk.title("student ID card")
tk.resizable(False,False)
tk.geometry("450x600+400+0")
tk.configure(bg="#d3d3d3")

BASE_DTR= os.path.dirname(os.path.abspath("Homs_University_logo1.png"))
logo_path=os.path.join(BASE_DTR,"Homs_University_logo1.png")
my_photo=PhotoImage(file=logo_path)
#my_photo=PhotoImage(file="12.png")

resize=my_photo.subsample(1,1)
label1=Label(image=resize ,bg="#d3d3d3").place(x=150, y=10)

Label(text="Student name :", bg="#d3d3d3",font=("Tagwal",10,"bold")).place(x=20 ,y=170)
n1=Entry(tk,font=("Tagwal",14,"bold"),justify="left", bg="#d3d3d3")
n1.place(x=120,y=170)
n2=Button(text="🔊",bg="green",fg="blue", command=getname)
n2.place(x=350,y=170)

Label(text="Collage :", bg="#d3d3d3",font=("Tagwal",10,"bold")).place(x=20 ,y=210)
c1=Entry(tk,font=("Tagwal",14,"bold"),justify="left", bg="#d3d3d3")
c1.place(x=120,y=210)
c2=Button(text="🔊",bg="green",fg="blue",command=getcollag)
c2.place(x=350,y=210)

Label(text="Major :", bg="#d3d3d3",font=("Tagwal",10,"bold")).place(x=20 ,y=250)
m1=Entry(tk,font=("Tagwal",14,"bold"),justify="left", bg="#d3d3d3")
m1.place(x=120,y=250)
m2=Button(text="🔊",bg="green",fg="blue",command=getmajor)
m2.place(x=350,y=250)

Label(text="Student Id :", bg="#d3d3d3",font=("Tagwal",10,"bold")).place(x=20 ,y=290)
id1=Entry(tk,font=("Tagwal",14,"bold"),justify="left", bg="#d3d3d3")
id1.place(x=120,y=290)
id2=Button(text="🔊",bg="green", fg="blue",command=getid)
id2.place(x=350,y=290)

b1=Button(text="✔",bg="green", fg="blue",command=save)
b1.place(x=50,y=330)
e1=Entry(tk,font=("Tagwal",14,"bold"),justify="left", bg="#d3d3d3")
e1.place(x=120,y=330)

b1=Button(text="Homs university",bg="green", fg="black",command=toggle_colleges)
b1.place(x=180,y=370)

my_frame =Frame(tk,bg="#d3d3d3",width=450,height=200)#height=600-400

#command=lambda: command بتسمحلي عرف دالة مباشرة ضمن ال 
bulid1=Button(my_frame,text="central office",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/SDcMX9sftEsLuZ7Q7"))
bulid1.place(x=80,y=10)

bulid2=Button(my_frame,text="Faculty of Science",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/7JfAHQv2PR19r8rU6"))
bulid2.place(x=280,y=10)

bulid3=Button(my_frame,text="Architecture Eng/Music Education",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/XdT7NThYL11CPMjB8"))
bulid3.place(x=80,y=40)

bulid4=Button(my_frame,text="Faculty of Civil Eng",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/YdwB2636jy1ZPRkE8"))
bulid4.place(x=280,y=40)

bulid5=Button(my_frame,text=" Faculty of H M K",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/Nk6Kckg9iDyebPco8"))
bulid5.place(x=80,y=70)

bulid6=Button(my_frame,text="Faculty of Medicine",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/DT7LBfkGm84gr8ot9"))
bulid6.place(x=280,y=70)

bulid7=Button(my_frame,text="Faculty of Education/agronomy",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/mEyphcDJesNAVuhD6"))
bulid7.place(x=80,y=100)

bulid8=Button(my_frame,text="Arts and humanities",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/7wjyW7g24L6pxZvh8"))
bulid8.place(x=280,y=100)

bulid9=Button(my_frame,text="Higher institute of languages",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/vsfVtL1watKSgna56"))
bulid9.place(x=80,y=130)

bulid10=Button(my_frame,text="Student union building",bg="green", fg="black",command=lambda:webbrowser.open("https://maps.app.goo.gl/rwRTVd2peTaSAyuL6"))
bulid10.place(x=280,y=130)


tk.mainloop()
