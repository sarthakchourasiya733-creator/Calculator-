import tkinter as tk
import math

def on_click(char):
    current = display_label.cget("text")
    if current == "Error": current = ""
    
    if char == 'AC': 
        new_text = ""
    elif char == '⌫':
        new_text = current[:-1]
    elif char == '=':
        try:
            expr = current.replace('×', '*').replace('÷', '/')
            res = str(eval(expr))
            new_text = res
        except:
            new_text = "Error"
    elif char == '√':
        try: new_text = str(math.sqrt(float(current)))
        except: new_text = "Error"
    elif char == 'x²': new_text = current + "**2"
    elif char == '%': new_text = current + "/100"
    elif char == 'π': new_text = current + str(math.pi)
    else: 
        new_text = current + char
    
    # Text update
    display_label.config(text=new_text)
    
    # Instant Font Size Logic
    length = len(new_text)
    if length > 20: font_size = 14
    elif length > 12: font_size = 22
    else: font_size = 35
    display_label.config(font=("Arial", font_size, "bold"))

root = tk.Tk()
root.title("Pro Calc Smooth")
root.geometry("350x550")
root.configure(bg="black")

# Entry ki jagah Label use kiya hai taaki font size smooth change ho
display_label = tk.Label(root, text="0", font=("Arial", 35, "bold"), 
                         bg="black", fg="white", anchor="e", padx=10)
display_label.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=20)

buttons = [
    ['1', '2', '3', '√'],
    ['4', '5', '6', 'x²'],
    ['7', '8', '9', '%'],
    ['AC', '0', '⌫', 'π'],
    ['+', '-', '×', '÷'],
    ['(', ')', '.', '*']
]

for r, row_data in enumerate(buttons, start=1):
    for c, b in enumerate(row_data):
        is_symbol = b in ['+', '-', '×', '÷', '⌫', '√', 'x²', '%', 'π', '(', ')', '.', '*']
        fg_color = "#CC5500" if is_symbol else "white"
        tk.Button(root, text=b, bg="black", fg=fg_color, font=("Arial", 16, "bold"), 
                  borderwidth=0, highlightthickness=0, relief="flat",
                  command=lambda x=b: on_click(x)).grid(row=r, column=c, padx=1, pady=1, sticky="nsew")

tk.Button(root, text="=", bg="#FF9800", fg="white", font=("Arial", 20, "bold"), 
          borderwidth=0, highlightthickness=0, relief="flat",
          command=lambda: on_click('=')).grid(row=7, column=0, columnspan=4, padx=1, pady=1, sticky="nsew")

for i in range(8): root.rowconfigure(i, weight=1)
for i in range(4): root.columnconfigure(i, weight=1)

root.mainloop()
