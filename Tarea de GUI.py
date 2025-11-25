#Emanuel zapata tarifa / emanuel.zapata050@pascualbravo.edu.co / 1039686050
#José Miguel Ramírez Cortés / jose.ramirez724@pascualbravo.edu.co / 1063787724

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

COLOR_FONDO = "#e0f7fa"
COLOR_BOTON = "#00796b"
COLOR_TEXTO = "#004d40"
COLOR_FONDO_SEC = "#b2dfdb"

def mostrar_mensaje():
    messagebox.showinfo("Mensaje", "¡Hola! Bienvenido a nuestra GUI")

def abrir_formulario():
    ventana_form = tk.Toplevel(ventana_principal)
    ventana_form.title("Formulario de Usuario")
    ventana_form.geometry("320x200")
    ventana_form.configure(bg=COLOR_FONDO_SEC)

    tk.Label(ventana_form, text="Escribe tu nombre:", font=("Arial", 11, "bold"), bg=COLOR_FONDO_SEC, fg=COLOR_TEXTO).pack(pady=8)
    entrada = tk.Entry(ventana_form, width=25)
    entrada.pack(pady=5)

    def saludar():
        nombre = entrada.get()
        if nombre.strip() == "":
            messagebox.showwarning("Advertencia", "Por favor escribe tu nombre.")
        else:
            messagebox.showinfo("Saludo", f"¡Hola, {nombre}! Qué más, ¿todo bienn? 😁")

    tk.Button(
        ventana_form, text="Enviar", command=saludar,
        bg=COLOR_BOTON, fg="white", activebackground="#004d40",
        cursor="hand2"
    ).pack(pady=10)

def abrir_pregunta():
    ventana_pregunta = tk.Toplevel(ventana_principal)
    ventana_pregunta.title("Pregunta lógica")
    ventana_pregunta.geometry("340x240")
    ventana_pregunta.configure(bg=COLOR_FONDO_SEC)

    tk.Label(ventana_pregunta, text="¿Cuánto es 10 + 10?", font=("Arial", 12, "bold"), bg=COLOR_FONDO_SEC, fg=COLOR_TEXTO).pack(pady=10)
    entrada_respuesta = tk.Entry(ventana_pregunta, width=15)
    entrada_respuesta.pack(pady=5)

    def verificar():
        respuesta = entrada_respuesta.get().strip()
        ventana_img = tk.Toplevel(ventana_pregunta)
        ventana_img.title("Resultado")
        ventana_img.geometry("300x330")
        ventana_img.configure(bg=COLOR_FONDO_SEC)

        ruta_correcto = r"C:\Users\User\OneDrive\Desktop\Emanuel\tarea\R.jpg"
        ruta_incorrecto = r"C:\Users\User\OneDrive\Desktop\Emanuel\tarea\depositphotos_574367430-stock-illustration-unsatisfied-emoji-emoticon-showing-thumb.jpg"

        if respuesta == "20":
            ruta = ruta_correcto
            texto = "¡Correcto! Eres todo un genio 😁"
        else:
            ruta = ruta_incorrecto
            texto = "Uy, respuesta incorrecta 😅"

        img = Image.open(ruta)
        img = img.resize((200, 200))
        img_tk = ImageTk.PhotoImage(img)

        tk.Label(ventana_img, text=texto, font=("Arial", 12, "bold"), bg=COLOR_FONDO_SEC, fg=COLOR_TEXTO).pack(pady=5)
        etiqueta = tk.Label(ventana_img, image=img_tk, bg=COLOR_FONDO_SEC)
        etiqueta.image = img_tk
        etiqueta.pack(pady=10)

    tk.Button(
        ventana_pregunta, text="Verificar", command=verificar,
        bg="#0288d1", fg="white", activebackground="#01579b",
        cursor="hand2"
    ).pack(pady=10)

ventana_principal = tk.Tk()
ventana_principal.title("Interfaz Gráfica de Emanuel Zapata y José Ramírez")
ventana_principal.geometry("420x320")
ventana_principal.configure(bg=COLOR_FONDO)

tk.Label(
    ventana_principal, text="¡Bienvenido a nuestra GUI!",
    font=("Arial", 14, "bold"), bg=COLOR_FONDO, fg=COLOR_TEXTO
).pack(pady=15)

tk.Button(
    ventana_principal, text="Mostrar mensaje", command=mostrar_mensaje,
    width=20, bg=COLOR_BOTON, fg="white", activebackground="#004d40",
    cursor="hand2"
).pack(pady=8)

tk.Button(
    ventana_principal, text="Abrir formulario", command=abrir_formulario,
    width=20, bg="#43a047", fg="white", activebackground="#1b5e20",
    cursor="hand2"
).pack(pady=8)

tk.Button(
    ventana_principal, text="Responder pregunta", command=abrir_pregunta,
    width=20, bg="#0288d1", fg="white", activebackground="#01579b",
    cursor="hand2"
).pack(pady=8)

ventana_principal.mainloop()



