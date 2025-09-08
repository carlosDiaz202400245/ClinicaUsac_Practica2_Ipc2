import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import os


def mostrar_ventana_graphviz(parent, ruta_imagen):
    ventana_imagen = tk.Toplevel(parent)
    ventana_imagen.title("Visualización de la Cola - Graphviz")
    ventana_imagen.geometry("600x400")

    try:
        imagen = Image.open(ruta_imagen)
        foto = ImageTk.PhotoImage(imagen)

        label_imagen = tk.Label(ventana_imagen, image=foto)
        label_imagen.image = foto  # Mantener una referencia
        label_imagen.pack(padx=10, pady=10, expand=True, fill=tk.BOTH)

        btn_cerrar = ttk.Button(ventana_imagen, text="Cerrar", command=ventana_imagen.destroy)
        btn_cerrar.pack(pady=10)

    except Exception as e:
        tk.Label(ventana_imagen, text=f"Error al cargar la imagen: {e}").pack(pady=10)
        ttk.Button(ventana_imagen, text="Cerrar", command=ventana_imagen.destroy).pack(pady=10)

    # Limpiar archivo temporal al cerrar la ventana
    def limpiar_al_cerrar():
        try:
            if os.path.exists(ruta_imagen):
                os.remove(ruta_imagen)
        except:
            pass
        ventana_imagen.destroy()

    ventana_imagen.protocol("WM_DELETE_WINDOW", limpiar_al_cerrar)