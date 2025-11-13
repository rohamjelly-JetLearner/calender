from tkinter import *
import calendar

def show():
    root1=Tk()
    root1.geometry('560x600')
    year=int(entry1.get())
    cal=calendar.calendar(year)
    display=Label(root1,text=cal)
    display.place(x=0,y=0)



root=Tk()
root.geometry('300x200')
root.config(bg='light blue')
label1=Label(root,text='CALENDER',bg='light blue',fg='black')
label1.place(x=125,y=0)
label2=Label(root,text='ENTER YEAR',bg='light blue',fg='black')
label2.place(x=125,y=25)
entry1=Entry(root,width=25)
entry1.place(x=85,y=50)
button1=Button(root,text='VIEW CALENDER',font=('Times New Roman',10,'bold'),width=15,command=show)
button1.place(x=110,y=75)
button=Button(root,text='EXIT',font=('Times New Roman',10,'bold'),width=5,command=root.destroy)
button.place(x=145,y=100)

root.mainloop()