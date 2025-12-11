import networkx as nx
import matplotlib.pyplot as plt

class GrafoSecuenciaGrados:
    def __init__(self, secuencia_grados):
        self.secuencia_grados = secuencia_grados
        self.grafo = nx.Graph()

    def crear_grafo(self):
        # Crear nodos
        nodos = range(len(self.secuencia_grados))
        self.grafo.add_nodes_from(nodos)

        # Conectar nodos según la secuencia de grados
        for i in range(len(self.secuencia_grados)):
            for j in range(self.secuencia_grados[i]):
                destino = (i + j + 1) % len(self.secuencia_grados)
                self.grafo.add_edge(i, destino)

    def dibujar_grafo(self):
        nx.draw(self.grafo, with_labels=True, node_color='lightblue', edge_color='gray')
        plt.show()

def es_secuencia_grafica(secuencia):
    suma = sum(secuencia)
    if suma % 2 != 0:
        return False  # La suma de los grados debe ser par

    secuencia_ordenada = sorted(secuencia, reverse=True)

    while True:
        if secuencia_ordenada[0] == 0:
            return True  # Todos los grados son cero

        primer_grado = secuencia_ordenada[0]
        if primer_grado >= len(secuencia_ordenada):
            return False  # Grado mayor o igual al número de nodos

        # Restar 1 a los siguientes "primer_grado" grados
        for i in range(1, primer_grado + 1):
            if secuencia_ordenada[i] == 0:
                return False  # No se puede restar 1 a un grado cero
            secuencia_ordenada[i] -= 1

        secuencia_ordenada[0] = 0  # Eliminar el primer grado
        secuencia_ordenada.sort(reverse=True)

def main():
    secuencia = input("Ingrese una secuencia de números separados por comas: ")
    secuencia_grados = list(map(int, secuencia.split(',')))

    if es_secuencia_grafica(secuencia_grados):
        print("La secuencia es gráfica. Dibujando el grafo...")
        grafo = GrafoSecuenciaGrados(secuencia_grados)
        grafo.crear_grafo()
        grafo.dibujar_grafo()
    else:
        print("La secuencia no es gráfica. No se puede dibujar el grafo.")

if __name__ == "__main__":
    main()
    
