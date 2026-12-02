import tkinter as tk


def press(key):
    current = display_var.get()
    display_var.set(current + str(key))


def clear():
    display_var.set("")


def calculate():
    try:
        expr = display_var.get()
        # Basic arithmetic characters allow karna
        allowed = set("0123456789+-*/(). ")
        if not expr or not set(expr).issubset(allowed):
            display_var.set("Error")
            return
        result = str(eval(expr))
        display_var.set(result)
    except ZeroDivisionError:
        display_var.set("Zero Div Error")
    except Exception:
        display_var.set("Error")


root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x420")
root.resizable(False, False)

display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 24),
    bd=10,
    relief=tk.RIDGE,
    justify="right",
    state="readonly",
)
display.pack(fill="x", padx=10, pady=15, ipady=10)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"],
]

frame = tk.Frame(root)
frame.pack(expand=True, fill="both", padx=10, pady=5)

for r_idx, row in enumerate(buttons):
    frame.rowconfigure(r_idx, weight=1)
    for c_idx, char in enumerate(row):
        frame.columnconfigure(c_idx, weight=1)
        if char == "C":
            cmd = clear
        elif char == "=":
            cmd = calculate
        else:
            cmd = lambda x=char: press(x)

        btn = tk.Button(
            frame,
            text=char,
            font=("Arial", 18, "bold"),
            command=cmd,
        )
        btn.grid(row=r_idx, column=c_idx, sticky="nsew", padx=4, pady=4)

root.mainloop()
