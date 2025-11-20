from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
root = Tk()
root.title('Denomination Counter')
root.configure(bg='#00ffff')
root.geometry('650x400')
#img = ImageTk.PhotoImage(Image.open([insert image here]).resize((300,300)))
l = Label(root, bg = 'light blue')
l.place(x=180,y=20)
l1 = Label(root, text="Halo my fellow existence! Welcome to Denomination Calculator", bg='#00ffff')
l1.place(relx=0.5,y=340, anchor=CENTER)
def msg():
    MsgBox = messagebox.showinfo("Alert","Do you want to calculate the denomination count?")
    if MsgBox == 'ok':
        topwin()
b1 = Button(root, text="Let's get started!",command=msg,bg='brown',fg='white')
b1.place(x=260,y=360)
def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="#c3c3c3")
    top.geometry("600x350+50+50")
    l = Label(top,text="Enter total amount",bg="#c3c3c3")
    e = Entry(top)
    ll = Label(top,text="No. of notes for each denomination")
    l1 = Label(top,text="2000",bg="#c3c3c3")
    l2 = Label(top,text="500",bg="#c3c3c3")
    l3 = Label(top,text="100",bg="#c3c3c3")
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    def calculator():
        try:
            global amount
            amount = int(e.get())
            n2k=amount//2000
            amount%=2000
            n500=amount//500
            amount%=500
            n100=amount//100
            amount%=100
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t1.insert(END,str(n2k))
            t2.insert(END,str(n500))
            t3.insert(END,n100)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
    btn = Button(top, text='Calculate', command=calculator, bg='brown', fg='white')
    l.place(x=230, y=50 )
    e.place(x=200, y=80 )
    btn.place(x=240, y=120 )
    ll.place(x=140, y=170 )
    l1.place(x=180, y=200 )
    l2.place(x=180, y=230 )
    l3.place(x=180, y=260 )
    t1.place(x=270, y=200 )
    t2.place(x=270, y=230 )
    t3.place(x=270, y=260)
    top.mainloop()
root.mainloop()

        
            
            

