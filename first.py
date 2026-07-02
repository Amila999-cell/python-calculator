import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operator = operator_var.get()

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 / num2
        elif operator == "%":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 % num2
        else:
            messagebox.showerror("Error", "Please select an operator!")
            return

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Main Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x250")
root.resizable(False, False)

# Number 1
tk.Label(root, text="Number 1").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

# Number 2
tk.Label(root, text="Number 2").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

# Operator
tk.Label(root, text="Select Operator").pack(pady=5)

operator_var = tk.StringVar(value="+")

operators = ["+", "-", "*", "/", "%"]
operator_menu = tk.OptionMenu(root, operator_var, *operators)
operator_menu.pack()

# Calculate Button
tk.Button(root, text="Calculate", command=calculate, bg="lightblue").pack(pady=10)

# Result Label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"))
result_label.pack()

root.mainloop()