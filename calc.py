import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("400x500")

def add_to_display(value):
    display.insert(tk.END, value)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

def all_clear():
    display.delete(0,tk.END)

display = tk.Entry(root, font=("Arial", 24), justify="right")
display.place(relx=0.05, rely=0.05, relwidth=0.90, relheight=0.15)

# Row 1: 7, 8, 9
button1 = tk.Button(root, text="7", font=("Arial", 18), command=lambda: add_to_display("7"))
button1.place(relx=0.05, rely=0.22, relwidth=0.28, relheight=0.13)

button2 = tk.Button(root, text="8", font=("Arial", 18), command=lambda: add_to_display("8"))
button2.place(relx=0.36, rely=0.22, relwidth=0.28, relheight=0.13)

button3 = tk.Button(root, text="9", font=("Arial", 18), command=lambda: add_to_display("9"))
button3.place(relx=0.67, rely=0.22, relwidth=0.28, relheight=0.13)

# Row 2: 4, 5, 6
button4 = tk.Button(root, text="4", font=("Arial", 18), command=lambda: add_to_display("4"))
button4.place(relx=0.05, rely=0.37, relwidth=0.28, relheight=0.13)

button5 = tk.Button(root, text="5", font=("Arial", 18), command=lambda: add_to_display("5"))
button5.place(relx=0.36, rely=0.37, relwidth=0.28, relheight=0.13)

button6 = tk.Button(root, text="6", font=("Arial", 18), command=lambda: add_to_display("6"))
button6.place(relx=0.67, rely=0.37, relwidth=0.28, relheight=0.13)

# Row 3: 1, 2, 3
button7 = tk.Button(root, text="1", font=("Arial", 18), command=lambda: add_to_display("1"))
button7.place(relx=0.05, rely=0.52, relwidth=0.28, relheight=0.13)

button8 = tk.Button(root, text="2", font=("Arial", 18), command=lambda: add_to_display("2"))
button8.place(relx=0.36, rely=0.52, relwidth=0.28, relheight=0.13)

button9 = tk.Button(root, text="3", font=("Arial", 18), command=lambda: add_to_display("3"))
button9.place(relx=0.67, rely=0.52, relwidth=0.28, relheight=0.13)

# Row 4: +, 0, -
buttonadd = tk.Button(root, text="+", font=("Arial", 18), command=lambda: add_to_display("+"))
buttonadd.place(relx=0.05, rely=0.67, relwidth=0.28, relheight=0.13)

button0 = tk.Button(root, text="0", font=("Arial", 18), command=lambda: add_to_display("0"))
button0.place(relx=0.36, rely=0.67, relwidth=0.28, relheight=0.13)

buttonsub = tk.Button(root, text="-", font=("Arial", 18), command=lambda: add_to_display("-"))
buttonsub.place(relx=0.67, rely=0.67, relwidth=0.28, relheight=0.13)

# Row 5: *, =, /
buttonmulti = tk.Button(root, text="*", font=("Arial", 18), command=lambda: add_to_display("*"))
buttonmulti.place(relx=0.05, rely=0.82, relwidth=0.28, relheight=0.13)

buttonequal = tk.Button(root, text="=", font=("Arial", 18), command=calculate)
buttonequal.place(relx=0.36, rely=0.82, relwidth=0.28, relheight=0.13)

buttondiv = tk.Button(root, text="/", font=("Arial", 18), command=lambda: add_to_display("/"))
buttondiv.place(relx=0.67, rely=0.82, relwidth=0.28, relheight=0.13)

buttonclear = tk.Button(root, text="AC", font=("Arial", 18), command=all_clear)
buttonclear.place(relx=0.05,rely=0.05,relwidth=0.28,relheight=0.15)

root.mainloop()