from tkinter import *
window = Tk()

e1 = Label(window, text = "Enter amount in US dollars")
e2_value = StringVar()
e2 = Entry(window, textvariable=e2_value)
e3 = Label(window, text = 'Canadian dollars')
e4 = Label(window, text = 'Austrailian dollars')
e5 = Label(window, text = 'New Zealand dollars')
e6 = Label(window, text= 'New Taiwan dollars')
e7 = Label(window, text= 'Zimbabwe dollars')
e8 = Label(window, text= 'Jamaican dollars')

t1 = Text(window, height=1 , width=20)
t2 = Text(window, height=1 , width=20)
t3 = Text(window, height=1 , width=20)
t4 = Text(window, height=1 , width=20)
t5 = Text(window, height=1 , width=20)
t6 = Text(window, height=1 , width=20)


def us_dollars():
    canada = float(e2_value.get()) * 1.4
    austrailia = float(e2_value.get()) * 1.51
    newzealand = float(e2_value.get()) * 1.71
    taiwan = float(e2_value.get()) * 30.39
    zimbabwe = float(e2_value.get()) * 322
    jamaica = float(e2_value.get()) * 160.67
    
    t1.delete("1.0", END)
    t1.insert(END, canada)

    t2.delete("1.0", END)
    t2.insert(END, austrailia)

    t3.delete("1.0", END)
    t3.insert(END, newzealand)

    t4.delete("1.0", END)
    t4.insert(END, taiwan)

    t5.delete("1.0", END)
    t5.insert(END, zimbabwe)

    t6.delete("1.0", END)
    t6.insert(END, jamaica)

b1 = Button(window, text = "Convert", command=us_dollars)

e1.grid(row = 0, column = 0)
e2.grid(row = 0, column = 1)

e3.grid(row = 1, column = 0)
e4.grid(row = 1, column = 1)
e5.grid(row = 1, column = 2)
e6.grid(row = 1, column = 3)
e7.grid(row = 1, column = 4)
e8.grid(row = 1, column = 5)


t1.grid(row = 2, column = 0)
t2.grid(row = 2, column = 1)
t3.grid(row = 2, column = 2)
t4.grid(row = 2, column = 3)
t5.grid(row = 2, column = 4)
t6.grid(row = 2, column = 5)

b1.grid(row = 0, column=2)

window.mainloop()