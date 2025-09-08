import tkinter as tk
from tkinter import ttk, messagebox
import graphviz
import tempfile
import os
from PIL import Image, ImageTk
from EstructuraBase import Cola

class SistemaTurnosApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Turnos Médicos - Clínica USAC")
        self.root.geometry("800x600")

        # Crear la cola de turnos
        self.cola_turnos = Cola()

        # Variables para los campos de entrada
        self.nombre_var = tk.StringVar()
        self.edad_var = tk.StringVar()
        self.especialidad_var = tk.StringVar()

        # Configurar la interfaz
        self.crear_interfaz()

        # Turno actual en atención
        self.turno_actual = None

    def crear_interfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configurar expansión
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Título
        titulo = ttk.Label(main_frame, text="Clínica USAC", font=("Arial", 16, "bold"))
        titulo.grid(row=0, column=0, columnspan=2, pady=10)

        # Frame de registro
        registro_frame = ttk.LabelFrame(main_frame, text="Registrar Nuevo Turno", padding="10")
        registro_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        registro_frame.columnconfigure(1, weight=1)

        # Campos de entrada
        ttk.Label(registro_frame, text="Nombre:").grid(row=0, column=0, sticky=tk.W, pady=5)
        nombre_entry = ttk.Entry(registro_frame, textvariable=self.nombre_var, width=30)
        nombre_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)

        ttk.Label(registro_frame, text="Edad:").grid(row=1, column=0, sticky=tk.W, pady=5)
        edad_entry = ttk.Entry(registro_frame, textvariable=self.edad_var, width=10)
        edad_entry.grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)

        ttk.Label(registro_frame, text="Especialidad:").grid(row=2, column=0, sticky=tk.W, pady=5)
        especialidades = ["Medicina General", "Pediatría", "Ginecología", "Dermatología"]
        especialidad_combo = ttk.Combobox(registro_frame, textvariable=self.especialidad_var,
                                          values=especialidades, state="readonly")
        especialidad_combo.grid(row=2, column=1, sticky=tk.W, pady=5, padx=5)

        # Botones de acción
        botones_frame = ttk.Frame(registro_frame)
        botones_frame.grid(row=3, column=0, columnspan=2, pady=10)

        ttk.Button(botones_frame, text="Agregar Turno", command=self.agregar_turno).pack(side=tk.LEFT, padx=5)
        ttk.Button(botones_frame, text="Atender Siguiente", command=self.atender_turno).pack(side=tk.LEFT, padx=5)
        ttk.Button(botones_frame, text="Ver Cola", command=self.mostrar_cola).pack(side=tk.LEFT, padx=5)
        ttk.Button(botones_frame, text="Ver Graphviz", command=self.mostrar_graphviz).pack(side=tk.LEFT, padx=5)

        # Frame de información de atención
        atencion_frame = ttk.LabelFrame(main_frame, text="En Atención", padding="10")
        atencion_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N), pady=10, padx=5)
        atencion_frame.columnconfigure(1, weight=1)

        ttk.Label(atencion_frame, text="Paciente:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.paciente_actual_var = tk.StringVar(value="Ninguno")
        ttk.Label(atencion_frame, textvariable=self.paciente_actual_var,
                  font=("Arial", 10, "bold")).grid(row=0, column=1, sticky=tk.W, pady=5)

        ttk.Label(atencion_frame, text="Especialidad:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.especialidad_actual_var = tk.StringVar(value="Ninguna")
        ttk.Label(atencion_frame, textvariable=self.especialidad_actual_var).grid(row=1, column=1, sticky=tk.W, pady=5)

        ttk.Label(atencion_frame, text="Tiempo estimado:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.tiempo_estimado_var = tk.StringVar(value="0 minutos")
        ttk.Label(atencion_frame, textvariable=self.tiempo_estimado_var).grid(row=2, column=1, sticky=tk.W, pady=5)

        # Frame de cola de espera
        cola_frame = ttk.LabelFrame(main_frame, text="Cola de Espera", padding="10")
        cola_frame.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10, padx=5)
        cola_frame.columnconfigure(0, weight=1)
        cola_frame.rowconfigure(0, weight=1)

        # Lista de espera
        self.lista_espera = tk.Listbox(cola_frame, height=15)
        self.lista_espera.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Scrollbar para la lista
        scrollbar = ttk.Scrollbar(cola_frame, orient=tk.VERTICAL, command=self.lista_espera.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.lista_espera.configure(yscrollcommand=scrollbar.set)

        # Configurar expansión de frames
        main_frame.rowconfigure(2, weight=1)
        cola_frame.rowconfigure(0, weight=1)
        cola_frame.columnconfigure(0, weight=1)

    def agregar_turno(self):
        nombre = self.nombre_var.get().strip()
        edad = self.edad_var.get().strip()
        especialidad = self.especialidad_var.get()

        if not nombre or not edad or not especialidad:
            messagebox.showerror("Error", "Por favor, complete todos los campos.")
            return

        try:
            edad = int(edad)
            if edad <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingrese una edad válida.")
            return

        # Calcular tiempo de espera estimado
        tiempo_espera = 0
        for turno in self.cola_turnos:
            tiempo_espera += turno.tiempo_estimado

        # Crear nuevo turno
        nuevo_turno = Turno(nombre, edad, especialidad)
        nuevo_turno.tiempo_espera = tiempo_espera

        # Agregar a la cola
        self.cola_turnos.encolar(nuevo_turno)

        # Actualizar la lista de espera
        self.actualizar_lista_espera()

        # Limpiar campos
        self.nombre_var.set("")
        self.edad_var.set("")
        self.especialidad_var.set("")

        messagebox.showinfo("Éxito",
                            f"Turno agregado para {nombre}.\nTiempo estimado de espera: {tiempo_espera} minutos.")

    def atender_turno(self):
        if self.cola_turnos.esta_vacia():
            messagebox.showinfo("Info", "No hay turnos pendientes.")
            return

        # Obtener el siguiente turno
        self.turno_actual = self.cola_turnos.desencolar()

        # Actualizar la información de atención
        self.paciente_actual_var.set(self.turno_actual.nombre)
        self.especialidad_actual_var.set(self.turno_actual.especialidad)
        self.tiempo_estimado_var.set(f"{self.turno_actual.tiempo_total()} minutos")

        # Actualizar la lista de espera
        self.actualizar_lista_espera()

        # Recalcular tiempos de espera para los turnos restantes
        tiempo_reducir = self.turno_actual.tiempo_estimado
        for turno in self.cola_turnos:
            turno.tiempo_espera = max(0, turno.tiempo_espera - tiempo_reducir)

        messagebox.showinfo("Turno Atendido",
                            f"Atendiendo a: {self.turno_actual.nombre}\n"
                            f"Especialidad: {self.turno_actual.especialidad}\n"
                            f"Tiempo estimado: {self.turno_actual.tiempo_estimado} minutos")

    def mostrar_cola(self):
        if self.cola_turnos.esta_vacia():
            messagebox.showinfo("Cola", "No hay pacientes en espera.")
        else:
            self.actualizar_lista_espera()
            # La cola ya se muestra en la interfaz, pero podríamos mostrar un resumen
            total_pacientes = len(self.cola_turnos)
            tiempo_total_espera = sum(turno.tiempo_espera for turno in self.cola_turnos)
            messagebox.showinfo("Estado de la Cola",
                                f"Total de pacientes en espera: {total_pacientes}\n"
                                f"Tiempo total de espera estimado: {tiempo_total_espera} minutos")

    def actualizar_lista_espera(self):
        self.lista_espera.delete(0, tk.END)

        for i, turno in enumerate(self.cola_turnos, 1):
            self.lista_espera.insert(tk.END,
                                     f"{i}. {turno.nombre} - {turno.especialidad} "
                                     f"(Espera: {turno.tiempo_espera} min)")

    def mostrar_graphviz(self):
        if self.cola_turnos.esta_vacia():
            messagebox.showinfo("Graphviz", "No hay turnos para visualizar.")
            return

        # Crear un nuevo gráfico
        dot = graphviz.Digraph(comment='Cola de Turnos Médicos')
        dot.attr(rankdir='LR')  # De izquierda a derecha

        # Agregar nodos para cada turno
        actual = self.cola_turnos.frente
        i = 0

        while actual is not None:
            turno = actual.dato
            label = f"{turno.nombre}\\n{turno.especialidad}\\n{turno.tiempo_espera} min espera"
            dot.node(str(i), label=label, shape='box')

            if actual.siguiente is not None:
                dot.edge(str(i), str(i + 1))

            actual = actual.siguiente
            i += 1

        # Agregar nodo de "En Atención" si hay uno
        if self.turno_actual:
            label = f"EN ATENCIÓN:\\n{self.turno_actual.nombre}\\n{self.turno_actual.especialidad}"
            dot.node('atencion', label=label, shape='ellipse', style='filled', fillcolor='lightblue')

        # Guardar y mostrar el gráfico
        temp_dir = tempfile.mkdtemp()
        file_path = os.path.join(temp_dir, 'cola_turnos')

        dot.render(file_path, format='png', cleanup=True)

        # Mostrar la imagen en una nueva ventana
        self.mostrar_imagen(f'{file_path}.png')

    def mostrar_imagen(self, ruta_imagen):
        ventana_imagen = tk.Toplevel(self.root)
        ventana_imagen.title("Visualización de la Cola - Graphviz")

        imagen = Image.open(ruta_imagen)
        foto = ImageTk.PhotoImage(imagen)

        label_imagen = tk.Label(ventana_imagen, image=foto)
        label_imagen.image = foto  # Mantener una referencia
        label_imagen.pack(padx=10, pady=10)

        btn_cerrar = ttk.Button(ventana_imagen, text="Cerrar", command=ventana_imagen.destroy)
        btn_cerrar.pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaTurnosApp(root)
    root.mainloop()