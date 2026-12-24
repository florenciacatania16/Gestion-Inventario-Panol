#Importo las funciones de los otros archivos que voy a utilizar
from inventario import (
    actualizar_stock,
    stock_critico,
    componentes_bloqueados
)

from archivos import (
    leer_archivos,
    stock_actualizado,
    alerta_compras,
    errores
)

from reportes import ordenar_componentes, graficar, recorrer_bloqueados


#Esta funcion ejecuta todas las partes del programa en orden
def ejecutar_programa():
    try:
        archivo = "stock_inicial.csv"
        stock, error_inventario = leer_archivos(archivo)

        archivo = "movimientos_semana.csv"
        movimientos, error_movimientos = leer_archivos(archivo)

    except FileNotFoundError as error:
        print("No se encontró el archivo:", error.filename)
        print("Verificá que esté en la carpeta del programa.")
        return

    #Busco los componentes que tuvieron errores en el stock inicial
    bloqueados = componentes_bloqueados(stock, error_inventario)

    #Aviso cuales son los componentes que no pueden tener movimientos
    recorrer_bloqueados(bloqueados)

    #Actualizo las cantidades segun los movimientos
    stock = actualizar_stock(stock, movimientos, error_movimientos, bloqueados)

    #Busco los componentes que tienen menos de 10 unidades
    avisos = stock_critico(stock)

    #Guardo el stock actualizado en un archivo
    stock_actualizado(stock)

    #Guardo las alertas de los componentes que hay que comprar
    alerta_compras(avisos)

    #Guardo los errores del inventario y de los movimientos
    errores(error_inventario, error_movimientos)

    #Ordeno los componentes y me quedo con los 5 de menor stock
    componentes_ordenados = ordenar_componentes(stock)

    #Muestro el grafico por pantalla
    graficar(componentes_ordenados)


#Esta funcion llama a la funcion que ejecuta el programa
def main():
    ejecutar_programa()

main()
