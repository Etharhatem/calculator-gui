#ethar hatem mohamed 
import tkinter as tk

# Main window
root = tk.Tk()
root.title("آلة حاسبة")
root.geometry("300x400")
root.resizable(False, False)

# Entry widget to show calculations
entry = tk.Entry(root, font=("Arial", 20), borderwidth=2, relief="ridge", justify="right")
entry.pack(fill="both", ipady=15)

# Function to add number or symbol
def click(value):
    entry.insert(tk.END, value)

# Function to clear display
def clear():
    entry.delete(0, tk.END)

# Function to calculate the result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "خطأ")

# Frame for buttons
btn_frame = tk.Frame(root)
btn_frame.pack(expand=True, fill="both")

buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+"),
]

for row in buttons:
    row_frame = tk.Frame(btn_frame)
    row_frame.pack(expand=True, fill="both")
    for btn_text in row:
        if btn_text == "=":
            btn = tk.Button(row_frame, text=btn_text, font=("Arial", 18),
                            command=calculate)
        else:
            btn = tk.Button(row_frame, text=btn_text, font=("Arial", 18),
                            command=lambda txt=btn_text: click(txt))

        btn.pack(side="left", expand=True, fill="both", padx=3, pady=3)

# Clear Button
clear_btn = tk.Button(root, text="مسح", font=("Arial", 18), bg="red", fg="white", command=clear)
clear_btn.pack(fill="both", padx=3, pady=3)

root.mainloop()