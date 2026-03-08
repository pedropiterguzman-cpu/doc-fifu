# Importación de librerías necesarias
import tkinter as tk
import math
import subprocess
import sys
import os

# Color verde estilo Pip-Boy
verde = "#00ff41"


# ─────────────────────────────────
# PANTALLA DE CARGA
# ─────────────────────────────────
def pantalla_carga():

    ventana = tk.Tk()
    ventana.title("PIP-OS Boot → Enclave")
    ventana.geometry("800x500")
    ventana.configure(bg="#000b00")

    canvas = tk.Canvas(ventana, bg="#000b00", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    lineas = [
        "************* PIP-OS V7.1 *************\n\n",
        "   COPYRIGHT 2076 ROBCO INDUSTRIES AND SECCION B STUDENTS\n\n",
        "         LOADER V7.1\n",
        "       EXEC VERSION 27.4k\n\n",
        "     64K RAM SYSTEM   30911 BYTES FREE\n\n",
        "        NO HOLOTAPE FOUND\n\n",
        "*     *     *     *     *     *     *\n",
        "GOOD                BLESS            AMERICA\n"
    ]

    indice_linea = 0
    indice_char = 0
    texto_id = None

    def escribir():

        nonlocal indice_linea, indice_char, texto_id

        if indice_linea < len(lineas):

            linea = lineas[indice_linea]

            if indice_char < len(linea):

                if texto_id is None:

                    texto_id = canvas.create_text(
                        400,
                        60,
                        text="",
                        fill=verde,
                        font=("Courier", 15, "bold"),
                        anchor="n",
                        justify="center"
                    )

                actual = canvas.itemcget(texto_id, "text")
                canvas.itemconfig(texto_id, text=actual + linea[indice_char])

                indice_char += 1
                ventana.after(35, escribir)

            else:

                indice_linea += 1
                indice_char = 0
                ventana.after(350, escribir)

        else:
            ventana.after(1800, mostrar_enclave)

    def mostrar_enclave():

        canvas.delete("all")

        cx, cy = 400, 240
        radio = 160

        for i in range(12):

            angulo = math.radians(i * 30)

            r = radio if i % 2 == 0 else radio * 0.88

            x = cx + r * math.cos(angulo)
            y = cy + r * math.sin(angulo)

            canvas.create_text(x, y, text="*", fill=verde, font=("Courier", 24, "bold"))

        canvas.create_text(cx, cy, text="E", fill=verde, font=("Courier New", 140, "bold"))

        canvas.create_text(
            cx,
            420,
            text="ENCLAVE PROTOCOL ACCESS GRANTED",
            fill=verde,
            font=("Courier", 16, "bold")
        )

        ventana.after(3000, lambda: abrir_menu(ventana))

    escribir()
    ventana.mainloop()


# ─────────────────────────────────
# MENÚ PRINCIPAL
# ─────────────────────────────────
def abrir_menu(ventana):

    for widget in ventana.winfo_children():
        widget.destroy()

    canvas = tk.Canvas(ventana, bg="#000b00", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    canvas.create_text(
        400,
        120,
        text="*******CHARGED SISTEM*******",
        fill=verde,
        font=("Courier", 26, "bold")
    )

    canvas.create_text(400, 220, text="1. tiro", fill=verde, font=("Courier", 18))
    canvas.create_text(400, 260, text="2. mru", fill=verde, font=("Courier", 18))
    canvas.create_text(400, 300, text="3. Caída Libre - Kaido suelta a Luffy", fill=verde, font=("Courier", 18))

    entrada = tk.Entry(
        ventana,
        font=("Courier", 16),
        bg="black",
        fg=verde,
        insertbackground=verde,
        justify="center"
    )

    entrada.place(x=350, y=360, width=100)

    mensaje_error = canvas.create_text(
        400,
        340,
        text="",
        fill=verde,
        font=("Courier", 14, "bold")
    )

    def ejecutar():

        opcion = entrada.get().strip()

        if opcion == "1":
            ejecutar_fisica()

        elif opcion == "2":
            ejecutar_animacion()

        elif opcion == "3":
            ejecutar_caida_libre_kaido()

        else:
            canvas.itemconfig(mensaje_error, text="ERROR DEL SISTEMA")

    tk.Button(
        ventana,
        text="EJECUTAR",
        command=ejecutar,
        bg="black",
        fg=verde,
        font=("Courier", 14)
    ).place(x=350, y=410, width=100)

    tk.Button(
        ventana,
        text="SALIR",
        command=ventana.destroy,
        bg="black",
        fg=verde,
        font=("Courier", 14)
    ).place(x=350, y=450, width=100)


# ─────────────────────────────────
# OPCIÓN 1 → Ejecutar fisica.py
# ─────────────────────────────────
def ejecutar_fisica():

    base = os.path.dirname(__file__)
    ruta = os.path.join(base, "fisica.py")

    if os.path.exists(ruta):

        print(f"Lanzando distancia mruv {ruta}")
        subprocess.Popen([sys.executable, ruta])

    else:

        print("No se encontró fisica.py")


# ─────────────────────────────────
# OPCIÓN 2 → Ejecutar goku.py
# ─────────────────────────────────
def ejecutar_animacion():

    base = os.path.dirname(__file__)
    ruta = os.path.join(base, "goku.py")

    if os.path.exists(ruta):

        print(f"Lanzando mru {ruta}")
        subprocess.Popen([sys.executable, ruta])

    else:

        print("No se encontró goku.py")


# ─────────────────────────────────
# OPCIÓN 3 → Caída libre Kaido
# ─────────────────────────────────
def ejecutar_caida_libre_kaido():

    base = os.path.dirname(__file__)
    ruta = os.path.join(base, "CaidaLibre_kaido.py")

    if os.path.exists(ruta):

        print("Lanzando simulación Kaido...")
        subprocess.Popen([sys.executable, ruta])

    else:

        print("No se encontró CaidaLibre_kaido.py")


# ─────────────────────────────────
# INICIO DEL PROGRAMA
# ─────────────────────────────────
if __name__ == "__main__":
    pantalla_carga()