from tkinter import *


main = Tk()
main.title("tk")
main.geometry("400x300")
titleLabel=Label(main,text="My APP",bg="black",fg="white",)
titleLabel.grid(row=0,column=0,sticky="ew")
namelabel = Label(main,text="Name")
namelabel.grid(row=1,column=0,pady=30)
nameEntrty=Entry(main)
nameEntrty.grid(row=1,column=1,padx=20)



EmailLabl=Label(main,text="Email")
EmailLabl.grid(column=0,row=2)
EmailEntrty=Entry(main)
EmailEntrty.grid(row=2,column=1,padx=30)

passwordlab=Label(main,text="Password")
passwordlab.grid(row=3,column=0,padx=10)
passwordEntrty=Entry(main,show="*")
passwordEntrty.grid(row=3,column=1,pady=30 ,padx=10)

main.mainloop()

