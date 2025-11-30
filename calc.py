import tkinter as tk

root = tk.Tk()
root.title("Calculator")

# Display variable
expression = tk.StringVar()
expression.set("0")

# Update display label
def update_display(value):
    if expression.get() == "0":
        expression.set(value)
    else:
        expression.set(expression.get() + value)

def clear_display():
    expression.set("0")

def evaluate_expression():
    try:
        result = eval(expression.get())
        expression.set(str(result))
    except Exception:
        expression.set("Error")

# Display label
label = tk.Label(root, textvariable=expression, font=("Arial", 24), bg="white", width=15, anchor='e')
label.grid(row=0, column=0, columnspan=4)

# Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('.', 4, 2), ('/', 4, 3),
    ('=', 5, 0, 4)
]

for (text, row, col, colspan) in [(*btn, 1) if len(btn) == 3 else btn for btn in buttons]:
    action = clear_display if text == 'C' else evaluate_expression if text == '=' else lambda char=text: update_display(char)
    tk.Button(root, text=text, font=("Arial", 18), command=action, width=5, height=2).grid(row=row, column=col, columnspan=colspan)

root.mainloop()