import tkinter as tk

# ---------------- Functions ---------------- #

def click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Keyboard support
def key_press(event):
    key = event.keysym

    # Numbers
    if event.char.isdigit():
        click(event.char)

    # Operators
    elif event.char in "+-*/.":
        click(event.char)

    # Enter = Calculate
    elif key == "Return":
        calculate()

    # Backspace = Delete last character
    elif key == "BackSpace":
        backspace()

    # Escape = Clear
    elif key == "Escape":
        clear()

# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x450")
root.resizable(False, False)

display = tk.Entry(root, font=("Arial", 20), justify="right", bd=8)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = [
    ('7',1,0),('8',1,1),('9',1,2),('/',1,3),
    ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
    ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
    ('0',4,0),('.',4,1),('=',4,2),('+',4,3),
]

for (text,row,col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, font=("Arial",18),
                        command=calculate, width=5, height=2,
                        bg="lightgreen")
    else:
        btn = tk.Button(root, text=text, font=("Arial",18),
                        command=lambda t=text: click(t),
                        width=5, height=2)

    btn.grid(row=row, column=col, padx=5, pady=5)

# Bottom buttons
tk.Button(root, text="C", font=("Arial",18), bg="tomato",
          command=clear, width=10, height=2).grid(row=5, column=0, columnspan=2, padx=5, pady=5)

tk.Button(root, text="⌫", font=("Arial",18), bg="orange",
          command=backspace, width=10, height=2).grid(row=5, column=2, columnspan=2, padx=5, pady=5)

# Enable keyboard
root.bind("<Key>", key_press)

# Focus on window
display.focus_set()

root.mainloop()