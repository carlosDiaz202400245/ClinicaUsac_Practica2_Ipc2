import graphviz
import tempfile
import os


def generar_grafico_cola(cola_turnos, turno_actual=None):
    if cola_turnos.esta_vacia():
        return None

    # Crear un nuevo gráfico
    dot = graphviz.Digraph(comment='Cola de Turnos Médicos')
    dot.attr(rankdir='LR')  # De izquierda a derecha

    # Agregar nodos para cada turno
    actual = cola_turnos.frente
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
    if turno_actual:
        label = f"EN ATENCIÓN:\\n{turno_actual.nombre}\\n{turno_actual.especialidad}"
        dot.node('atencion', label=label, shape='ellipse', style='filled', fillcolor='lightblue')
        if not cola_turnos.esta_vacia():
            dot.edge('atencion', '0', style='dashed')

    # Guardar el gráfico
    temp_dir = tempfile.mkdtemp()
    file_path = os.path.join(temp_dir, 'cola_turnos')

    dot.render(file_path, format='png', cleanup=True)

    return f'{file_path}.png'