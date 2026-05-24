import tkinter as tk
from tkinter import messagebox

porcientaje = {
    "1 a 6":  [2, 3, 4, 5, 6],
    "7 a 10": [4, 5, 6, 7, 8],
    "11 a 18":[6, 7, 8, 9, 10],
    "19 a 24":[8, 9, 10, 11, 12],
    "25 a 48":[10, 11, 12, 13, 14]
}

# ── Lógica (igual que antes) ──────────────────────────────
def obtener_indice(presio):
    if 500000 <= presio <= 1000000:   return 0
    elif presio <= 1500000:           return 1
    elif presio <= 2000000:           return 2
    elif presio <= 3000000:           return 3
    else:                             return 4

def obtener_clave(cuotas):
    if 1 <= cuotas <= 6:    return "1 a 6"
    elif cuotas <= 10:      return "7 a 10"
    elif cuotas <= 18:      return "11 a 18"
    elif cuotas <= 24:      return "19 a 24"
    elif cuotas <= 48:      return "25 a 48"
    else:                   return None

# ── Función que se ejecuta al presionar el botón ──────────
def calcular():
    try:
        marca    = entry_marca.get()
        pulgadas = entry_pulgadas.get()
        presio   = float(entry_presio.get())
        cuotas   = int(entry_cuotas.get())

        clave  = obtener_clave(cuotas)
        if not clave:
            messagebox.showerror("Error", "Cuotas deben ser entre 1 y 48")
            return

        indice           = obtener_indice(presio)
        porcentaje       = porcientaje[clave][indice]
        valor_interes    = presio * (porcentaje / 100)
        valor_cuota      = (presio + valor_interes) / cuotas

        # Limpia el área de texto y escribe el resultado
        resultado.delete("1.0", tk.END)   # borra todo el texto anterior
        resultado.insert(tk.END, f"Marca: {marca} {pulgadas}'\n")
        resultado.insert(tk.END, "-" * 40 + "\n")

        for i in range(1, cuotas + 1):
            resultado.insert(tk.END, f"Cuota #{i:<5}  ${valor_cuota:,.0f}\n")

        resultado.insert(tk.END, "-" * 40 + "\n")
        resultado.insert(tk.END, f"Valor original:   ${presio:,.0f}\n")
        resultado.insert(tk.END, f"Valor financiado: ${presio + valor_interes:,.0f}\n")
        resultado.insert(tk.END, f"Tasa de interés:  {porcentaje}%\n")

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos válidos")

# ── Construcción de la ventana ────────────────────────────
ventana = tk.Tk()
ventana.title("Flamingo - Calculadora de Cuotas")
ventana.geometry("450x600")

# Título
tk.Label(ventana, text="FLAMINGO", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

# Campos de entrada  (Label + Entry por cada uno)
campos = [("Marca:", 1), ("Pulgadas:", 2), ("Precio $:", 3), ("Cuotas:", 4)]
entradas = {}

for texto, fila in campos:
    tk.Label(ventana, text=texto, font=("Arial", 11)).grid(row=fila, column=0, padx=20, pady=5, sticky="e")
    entrada = tk.Entry(ventana, font=("Arial", 11), width=20)
    entrada.grid(row=fila, column=1, padx=20, pady=5)
    entradas[texto] = entrada

# Asigna cada Entry a su variable
entry_marca    = entradas["Marca:"]
entry_pulgadas = entradas["Pulgadas:"]
entry_presio   = entradas["Precio $:"]
entry_cuotas   = entradas["Cuotas:"]

# Botón calcular
tk.Button(ventana, text="Calcular", font=("Arial", 12, "bold"),
          bg="#e63946", fg="white", command=calcular).grid(row=5, column=0, columnspan=2, pady=15)

# Área de resultados
resultado = tk.Text(ventana, width=45, height=18, font=("Courier", 10))
resultado.grid(row=6, column=0, columnspan=2, padx=20)

ventana.mainloop()