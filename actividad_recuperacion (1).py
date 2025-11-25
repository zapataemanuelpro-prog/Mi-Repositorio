# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox,filedialog
from PIL import Image, ImageTk

usuarios = {"admin": "1234"}

def main():
    ventana = tk.Tk()
    ventana.title("WELCOME , BIENVENIDOS A NUESTRA PRIMERA GUI")
    ventana.geometry("500x500")
    ventana.config(bg="#00796B")

    ventana.columnconfigure(0, weight=1)
    ventana.columnconfigure(1, weight=1)
    ventana.columnconfigure(2, weight=1)

 
    titulo = tk.Label(
        ventana,
        text="BIENVENIDOS A GUI",
        font=("Times New Roman", 16, "italic"),
        bg="#00796B",
        fg="white"
    )
    titulo.grid(row=0, column=1, pady=40)

    subtitulo = tk.Label(
        ventana,
        text="Elige una opcion:",
        font=("Times New Roman", 14),
        bg="#00796B",
        fg="white"
    )
    subtitulo.grid(row=1, column=1, pady=10)

    def inicio_sesion():
        login = tk.Toplevel(ventana)
        login.title("Iniciar sesion")
        login.geometry("400x400")
        login.config(bg="#263238")


        tk.Label(
            login,
            text = "Usuario",
            bg = "#263238",
            fg = "white",
            font=("Times New Roman",12)).pack(pady=5)
        entrada_user = tk.Entry(login, width = 30)
        entrada_user.pack( pady = 5)
        entrada_user.focus_set()

        tk.Label(login,
                 text="Contraseña:",
                 bg="#263238",
                 fg="white",
                 font=("Arial", 12)).pack(pady=5)
        entrada_contra = tk.Entry(login,
                                  show=":)",
                                  width=30)
        entrada_contra.pack(pady=5)

        def seguridad():
            if entrada_contra.cget("show")=="":
                entrada_contra.config(show = ":)")
                boton_mostrar.config(text=";) Mostrar")

            else:
                entrada_contra.config(show="")
                boton_mostrar.config(" ;( Ocultar")

        boton_mostrar = tk.Button(login,
                                  text=";) Mostrar",
                                  command= seguridad,
                                  bg="#00796B",
                                  fg="white",
                                  font=("Arial", 9))
        boton_mostrar.pack(pady=5)


        def validar(event=None):
            usuario = entrada_user.get()
            contra = entrada_contra.get()
            if usuario in usuarios and usuarios[usuario] == contra:
                messagebox.showinfo("Bienvenido", f"Hola, {usuario}!")
                login.destroy()
                abrir_visualizador()
            else:
                messagebox.showerror("Error", "Usuario o contraseña incorrectos")

        login.bind("<Return>", validar)

        tk.Button(
            login, text="Ingresar", bg="#00796B", fg="white", font=("Arial", 11, "bold"),
            command=validar
        ).pack(pady=10)

        
        def volver():
            login.destroy()
            ventana.deiconify()

        tk.Button(login, text="⬅ Volver", bg="#b71c1c", fg="white", font=("Arial", 10, "bold"), command=volver).pack(pady=5)



    def registrar_usuario():
        ventana.withdraw()
        registro = tk.Toplevel(ventana)
        registro.title("Registrar nuevo usuario")
        registro.geometry("400x320")
        registro.config(bg="#263238")

        tk.Label(registro, text="Nuevo usuario:", bg="#263238", fg="white", font=("Arial", 12)).pack(pady=5)
        entrada_usuario = tk.Entry(registro, width=30)
        entrada_usuario.pack(pady=5)
        entrada_usuario.focus_set()

        tk.Label(registro, text="Contraseña:", bg="#263238", fg="white", font=("Arial", 12)).pack(pady=5)
        entrada_contra = tk.Entry(registro, show="*", width=30)
        entrada_contra.pack(pady=5)

        def toggle_password():
            if entrada_contra.cget("show") == "":
                entrada_contra.config(show="*")
                btn_mostrar.config(text=";) Mostrar")
            else:
                entrada_contra.config(show="")
                btn_mostrar.config(text=";( Ocultar")

        btn_mostrar = tk.Button(registro, text="; )Mostrar", command=toggle_password, bg="#00796B", fg="white", font=("Arial", 9))
        btn_mostrar.pack(pady=5)

        def guardar_usuario():
            nuevo_user = entrada_usuario.get()
            nueva_contra = entrada_contra.get()
            if nuevo_user == "" or nueva_contra == "":
                messagebox.showwarning("Campos vacíos", "Debe llenar todos los campos.")
            elif nuevo_user in usuarios:
                messagebox.showwarning("Error", "El usuario ya existe.")
            else:
                usuarios[nuevo_user] = nueva_contra
                messagebox.showinfo("Éxito", f"Usuario '{nuevo_user}' registrado correctamente.")
                registro.destroy()
                ventana.deiconify()

        tk.Button(
            registro, text="Registrar", bg="#00796B", fg="white", font=("Arial", 11, "bold"),
            command=guardar_usuario
        ).pack(pady=10)

        def volver():
            registro.destroy()
            ventana.deiconify()

        tk.Button(registro, text="⬅ Volver", bg="#b71c1c", fg="white", font=("Arial", 10, "bold"), command=volver).pack(pady=5)


    def abrir_visualizador():
        visor = tk.Toplevel(ventana)
        visor.title("Visor de imágenes")
        visor.geometry("500x500")
        visor.config(bg="#37474F")

        tk.Label(
            visor, text="Selecciona una imagen para ver", 
            font=("Arial", 14, "bold"), bg="#37474F", fg="white"
        ).pack(pady=10)

        lbl_imagen = tk.Label(visor, bg="#37474F")
        lbl_imagen.pack(pady=10)

        def cargar_imagen():
            ruta = filedialog.askopenfilename(
                title="Seleccionar imagen",
                filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png *.gif")]
            )
            if ruta:
                img = Image.open(ruta)
                img = img.resize((300, 300))
                img_tk = ImageTk.PhotoImage(img)
                lbl_imagen.config(image=img_tk)
                lbl_imagen.image = img_tk

        tk.Button(
            visor, text="Cargar imagen", bg="#00796B", fg="white",
            font=("Arial", 11, "bold"), command=cargar_imagen
        ).pack(pady=15)

     
        def volver():
            visor.destroy()
            ventana.deiconify()

        tk.Button(visor, text="⬅ Volver", bg="#b71c1c", fg="white", font=("Arial", 10, "bold"), command=volver).pack(pady=10)

       
    boton_1 = tk.Button(
        ventana,
        text="INICIO DE SESION",
        width=40,
        bg="#004D40",
        fg="white",
        font=("Arial", 11),
        relief="raised",
        cursor="spider",
        command=inicio_sesion
    )
    boton_1.grid(row=2, column=1, pady=10)

    boton_2 = tk.Button(
        ventana,
        text="REGISTRAR",
        width=40,
        bg="#004D40",
        fg="white",
        font=("Arial", 11),
        relief="raised",
        cursor="pencil",
        command=registrar_usuario
    )
    boton_2.grid(row=3, column=1, pady=10)


    pie_pagina = tk.Label(
        ventana,
        text="@coquito_amarillo",
        font=("Arial", 8, "italic"),
        bg="#004D40",
        fg="white",
        
    )
    
    pie_pagina.place(relx=0.5, rely=1.0, anchor="s", relwidth=1)

    
    def adaptar(event):
        ancho = ventana.winfo_width()

        if ancho < 600:

            titulo.grid_configure(column=1, sticky="")
            subtitulo.grid_configure(column=1, sticky="")
            boton_1.grid_configure(column=1, sticky="")
            boton_2.grid_configure(column=1, sticky="")
        else:
            titulo.grid_configure(column=0, sticky="w", padx=40)
            subtitulo.grid_configure(column=0, sticky="w", padx=40)
            boton_1.grid_configure(column=0, sticky="w", padx=40)
            boton_2.grid_configure(column=0, sticky="w", padx=40)

    ventana.bind("<Configure>", adaptar)



    ventana.mainloop()


if __name__ == "__main__":
    main()
