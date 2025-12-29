import tkinter as tk

calculation = ""

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_result.delete(1.0, "end")
    text_result.insert(1.0, calculation)

def evaluate_calculation():
    global calculation
    try:
        result = str(eval(calculation))  # Evaluate the expression
        text_result.delete(1.0, "end")
        text_result.insert(1.0, result)
        calculation = result  # So you can continue calculations
    except Exception:
        text_result.delete(1.0, "end")
        text_result.insert(1.0, "Error")
        calculation = ""

def clear_field():
    global calculation
    calculation = ""
    text_result.delete(1.0, "end")

root = tk.Tk()
root.title("Calculator")
root.geometry("300x450") 

text_result = tk.Text(root, height=2, width=16, font=("Arial", 24))
text_result.grid(columnspan=4)

# Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
    'C'
]

row_val = 1
col_val = 0

for button in buttons:
    if button == "=":
        b = tk.Button(root, text=button, width=5, height=2, font=("Arial", 14), command=evaluate_calculation)
    elif button == "C":
        b = tk.Button(root, text=button, width=5, height=2, font=("Arial", 14), command=clear_field)
    else:
        b = tk.Button(root, text=button, width=5, height=2, font=("Arial", 14),
                      command=lambda x=button: add_to_calculation(x))
    
    b.grid(row=row_val, column=col_val, padx=5, pady=5)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()
