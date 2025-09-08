
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

    def __str__(self):
        return str(self.dato)


class Cola:
    def __init__(self):
        self.frente = None  # Primer elemento de la cola
        self.final = None  # Último elemento de la cola
        self.longitud = 0

    def encolar(self, dato):
        """Agrega un elemento al final de la cola"""
        nuevo_nodo = Nodo(dato)

        if self.esta_vacia():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo

        self.longitud += 1

    def desencolar(self):
        """Elimina y retorna el elemento del frente de la cola"""
        if self.esta_vacia():
            return None

        dato = self.frente.dato
        self.frente = self.frente.siguiente

        # Si la cola queda vacía, actualizar el final
        if self.frente is None:
            self.final = None

        self.longitud -= 1
        return dato

    def frente_cola(self):
        """Retorna el elemento del frente sin eliminarlo"""
        if self.esta_vacia():
            return None
        return self.frente.dato

    def esta_vacia(self):
        """Verifica si la cola está vacía"""
        return self.frente is None

    def __len__(self):
        """Retorna la cantidad de elementos en la cola"""
        return self.longitud

    def __iter__(self):
        """Iterador para recorrer la cola"""
        actual = self.frente
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

