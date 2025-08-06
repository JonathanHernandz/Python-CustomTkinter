import sys
import os
from PIL import Image
from customtkinter import CTkImage
import customtkinter as ctk
import threading
import time


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class VentanaPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()

        ruta_icono = resource_path("img/logotipo.ico")
        self.iconbitmap(ruta_icono)

        self.title("Aplicación Industrial")
        self.geometry("600x400")
        self.resizable(False, False)


        
        #imagen = Image.open("C:/Users/HP/source/aplicacionindustrial/img/logotipo.png")

        # Cargar logo
       #from PIL import Image

        try:
            # Cargar imagen del logo
            ruta_logo = resource_path("img/logotipo.jpg")
            imagen = Image.open(ruta_logo)

            # Crear CTkImage con tamaño visual (sin usar .resize())
            ctk_imagen = CTkImage(light_image=imagen, size=(200, 200))  # Tamaño que quieras

            # Mostrar en etiqueta
            logo_label = ctk.CTkLabel(self, image=ctk_imagen, text="")
            logo_label.pack(pady=20)

            self.logo_img = ctk_imagen  # importante mantener referencia
        except FileNotFoundError:
            error_label = ctk.CTkLabel(self, text="Logo no encontrado", text_color="red")
            error_label.pack(pady=20)


        # Título
        self.titulo = ctk.CTkLabel(self, text="Bienvenido", font=ctk.CTkFont(size=20, weight="bold"))
        self.titulo.pack(pady=10)

        # Botón empezar
        #self.btn_empezar = ctk.CTkButton(self, text="Empezar", command=self.abrir_aplicacion)
        self.btn_empezar = ctk.CTkButton(
            self,
            text="Empezar",
            command=self.abrir_aplicacion,
            width=200,
            height=50,
            font=ctk.CTkFont(size=18, weight="bold")
        )
        self.btn_empezar.pack(pady=20)

    def abrir_aplicacion(self):
        # Aquí puedes cerrar esta ventana y abrir otra, o esconderla y mostrar otra pantalla
        self.destroy()
        app = VentanaProcesamiento()  # Llamamos a la siguiente ventana
        app.mainloop()

# Ejemplo de segunda ventana (como la que hiciste antes)
class VentanaProcesamiento(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Procesador de Datos")
        self.geometry("600x400")

        ruta_icono = resource_path("img/logotipo.ico")
        self.iconbitmap(ruta_icono)

        self.label = ctk.CTkLabel(self, text="Carga tu archivo de datos")
        self.label.pack(pady=20)

        self.btn_cargar = ctk.CTkButton(self, text="Seleccionar archivo", command=self.cargar_archivo)
        self.btn_cargar.pack(pady=10)

        self.mensaje = ctk.CTkLabel(self, text="")
        self.mensaje.pack(pady=10)


        # ✅ Nuevo botón "Elaborar Documento"
        self.btn_generar = ctk.CTkButton(
            self,
            text="Elaborar Documento",
            command=self.generar_documento,  # definirás esta función
            width=200,
            height=40,
            font=ctk.CTkFont(size=16)
        )
        self.btn_generar.pack(pady=10)

        self.mensaje = ctk.CTkLabel(self, text="")
        self.mensaje.pack(pady=10)

        # Barra de progreso (inicialmente oculta)
        self.progressbar = ctk.CTkProgressBar(self, width=300)
        self.progressbar.set(0)
        self.progressbar.pack(pady=10)
        self.progressbar.pack_forget()  # la ocultamos hasta que se use


    def cargar_archivo(self):
        from tkinter import filedialog, messagebox
        import pandas as pd
        import os

        ruta = filedialog.askopenfilename(
            filetypes=[("Archivos de datos", "*.csv *.xlsx *.xls"), ("Todos los archivos", "*.*")]
        )
        if ruta:
            try:
                extension = os.path.splitext(ruta)[1].lower()
                if extension == ".csv":
                    df = pd.read_csv(ruta)
                elif extension in [".xlsx", ".xls"]:
                    df = pd.read_excel(ruta, engine='openpyxl')
                else:
                    raise ValueError("Tipo de archivo no soportado.")
                self.mensaje.configure(text=f"Archivo cargado con {len(df)} registros.")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar el archivo:\n{e}")

    def generar_documento(self):
        from tkinter import messagebox

        self.progressbar.set(0)
        self.progressbar.pack()

        def proceso_generacion():
            # Simulación de proceso largo
            for i in range(101):
                time.sleep(0.02)  # puedes ajustar esto o quitarlo y usar tu lógica real
                self.progressbar.set(i / 100)

            # Ocultar barra y mostrar mensaje cuando termine
            self.after(0, self.progressbar.pack_forget)
            self.after(0, lambda: messagebox.showinfo("Documento", "Reporte elaborado con Éxito."))

        # Ejecuta en segundo hilo para no congelar la interfaz
        threading.Thread(target=proceso_generacion, daemon=True).start()

if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
