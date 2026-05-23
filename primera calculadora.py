import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Calculadora")
root.geometry("400x550")
root.resizable(0, 0)
root.configure(bg="#1a1a2e")

color_texto = "#d0d0e8"
color_boton = "#3A3A3A"
color_operador = "#303030"
color_texto_op = "#474747"
color_boton_igual = "#00ff15"
color_boton_clear = "#15FF00"
color_texto_clear = "#3b3737"
color_fondo_pantalla = "#464646"

expression = ""
ultimo_resultado = False

screen_text = tk.StringVar()
expr_text = tk.StringVar()

frame_pantalla = tk.Frame(root, bg=color_fondo_pantalla)
frame_pantalla.grid(row=0, column=0, columnspan=4, sticky="we", padx=15, pady=(15, 10), ipady=10)

expr_label = tk.Label(frame_pantalla, textvariable=expr_text, font=("Courier", 13),
                      bg=color_fondo_pantalla, fg="#555577", anchor="e", padx=14)
expr_label.pack(fill="x")

screen_label = tk.Label(frame_pantalla, textvariable=screen_text, font=("Courier", 34, "bold"),
                        bg=color_fondo_pantalla, fg=color_texto, anchor="e", padx=14)
screen_label.pack(fill="x")

screen_text.set("0")

def press(num):
    global expression, ultimo_resultado
    ops = ["+", "-", "*", "/"]
    if ultimo_resultado and str(num) not in ops:
        expression = ""
    ultimo_resultado = False
    if str(num) == ".":
        partes = expression.replace("*", "+").replace("/", "+").replace("-", "+").split("+")
        if "." in partes[-1]:
            return
    if str(num) in ops and expression and expression[-1] in ops:
        expression = expression[:-1]
    expression += str(num)
    screen_text.set(expression.replace("*", "x").replace("/", "/"))
    expr_text.set("")

def retroceder():
    global expression, ultimo_resultado
    if ultimo_resultado:
        limpiar()
        return
    expression = expression[:-1]
    screen_text.set(expression or "0")

def equalpress():
    global expression, ultimo_resultado
    try:
        expr_text.set(screen_text.get())
        result = eval(expression)
        result = int(result) if result == int(result) else round(result, 10)
        screen_text.set(str(result))
        expression = str(result)
        ultimo_resultado = True
    except ZeroDivisionError:
        messagebox.showerror("Error", "No se puede dividir entre cero")
        screen_text.set("0")
        expression = ""
    except:
        messagebox.showerror("Error", "Entrada no valida")
        screen_text.set("0")
        expression = ""

def limpiar():
    global expression, ultimo_resultado
    expression = ""
    screen_text.set("0")
    expr_text.set("")
    ultimo_resultado = False

for col in range(4):
    root.grid_columnconfigure(col, weight=1)

tk.Button(root, text="C", font=("Arial", 16, "bold"), bg=color_boton_clear,
          fg=color_texto_clear, relief="flat", cursor="hand2",
          command=limpiar).grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="nsew", ipady=10)

tk.Button(root, text="<-", font=("Arial", 16), bg=color_operador,
          fg=color_texto_op, relief="flat", cursor="hand2",
          command=retroceder).grid(row=1, column=2, padx=5, pady=5, sticky="nsew", ipady=10)

tk.Button(root, text="/", font=("Arial", 18), bg=color_operador,
          fg=color_texto_op, relief="flat", cursor="hand2",
          command=lambda: press("/")).grid(row=1, column=3, padx=5, pady=5, sticky="nsew", ipady=10)

numeros = [
    ("7", 2, 0), ("8", 2, 1), ("9", 2, 2),
    ("4", 3, 0), ("5", 3, 1), ("6", 3, 2),
    ("1", 4, 0), ("2", 4, 1), ("3", 4, 2),
]

operadores = [
    ("x", "*", 2, 3),
    ("-", "-", 3, 3),
    ("+", "+", 4, 3),
]

for text, row, col in numeros:
    tk.Button(root, text=text, font=("Arial", 18), bg=color_boton,
              fg=color_texto, relief="flat", cursor="hand2",
              command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5, sticky="nsew", ipady=10)

for label, valor, row, col in operadores:
    tk.Button(root, text=label, font=("Arial", 18), bg=color_operador,
              fg=color_texto_op, relief="flat", cursor="hand2",
              command=lambda v=valor: press(v)).grid(row=row, column=col, padx=5, pady=5, sticky="nsew", ipady=10)

tk.Button(root, text="0", font=("Arial", 18), bg=color_boton,
          fg=color_texto, relief="flat", cursor="hand2",
          command=lambda: press("0")).grid(row=5, column=0, columnspan=2, padx=5, pady=5, sticky="nsew", ipady=10)

tk.Button(root, text=".", font=("Arial", 18), bg=color_boton,
          fg=color_texto, relief="flat", cursor="hand2",
          command=lambda: press(".")).grid(row=5, column=2, padx=5, pady=5, sticky="nsew", ipady=10)

tk.Button(root, text="=", font=("Arial", 20, "bold"), bg=color_boton_igual,
          fg="#ffffff", relief="flat", cursor="hand2",
          command=equalpress).grid(row=5, column=3, padx=5, pady=5, sticky="nsew", ipady=10)

def tecla(event):
    k = event.keysym
    if k in "0123456789":
        press(k)
    elif k == "period":
        press(".")
    elif k == "plus":
        press("+")
    elif k == "minus":
        press("-")
    elif k == "asterisk":
        press("*")
    elif k == "slash":
        press("/")
    elif k in ("Return", "equal"):
        equalpress()
    elif k == "BackSpace":
        retroceder()
    elif k == "Escape":
        limpiar()

root.bind("<Key>", tecla)
root.mainloop()