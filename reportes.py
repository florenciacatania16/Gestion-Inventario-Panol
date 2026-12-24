#Libreria para graficar
import matplotlib.pyplot as plt


#Esta funcion ordena los componentes de menor a mayor y guarda los primeros 5
def ordenar_componentes(stock):
    componentes_ordenados = {}
    componentes = []

    #Guardo los nombres de los componentes en una lista para poder ordenarlos
    for componente in stock:
        componentes.append(componente)

    #Comparo las cantidades y cambio de lugar los componentes cuando es necesario
    for i in range(len(componentes)):
        for j in range(len(componentes) - 1 - i):
            if stock[componentes[j]] > stock[componentes[j + 1]]:
                aux = componentes[j]
                componentes[j] = componentes[j + 1]
                componentes[j + 1] = aux

    #Guardo en un diccionario los 5 componentes que tienen menos stock
    for i in range(5):
        if i < len(componentes):
            componente = componentes[i]
            componentes_ordenados[componente] = stock[componente]

    return componentes_ordenados


#Esta funcion hace un grafico con los 5 componentes que tienen menor cantidad
def graficar(componentes_ordenados):
    listaX = []
    listaY = []
    for componente in componentes_ordenados:
        listaX.append(componente)
        listaY.append(componentes_ordenados[componente])

    #Hago el grafico
    fig, ax = plt.subplots()
    ax.barh(listaX, listaY)
    plt.xlabel("Cantidad")
    plt.ylabel("Componentes")
    plt.title("5 componentes con menor stock")
    plt.grid(False)
    plt.show()


#Esta funcion recorre los componentes bloqueados y avisa cuales son
def recorrer_bloqueados(bloqueados):
    for componente in bloqueados:
        print("El stock inicial de este componente tiene un error, se rechazan sus movimientos: ", componente)
