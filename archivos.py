
#Esta funcion lee los archivos y separa los datos para guardar el stock, los movimientos y los errores
def leer_archivos(archivo):
    stock = {}
    movimientos = []
    errores = []
    i = 0

    with open(archivo, "r") as contenido:
        for linea in contenido:
            #Salteo la primera linea porque tiene los titulos
            if i > 0:

                #Separo los datos de cada linea usando la coma
                dato = linea.strip().split(",")

                #Verifico que la linea tenga dos datos y guardo el nombre del componente y su cantidad
                if len(dato) == 2:
                    componente = dato[0].strip()
                    cantidad = dato[1].strip()

                    #Intento convertir la cantidad a un numero entero
                    try:
                        cantidad = int(cantidad)
                        #Si estoy leyendo el stock inicial verifico que los datos sean correctos
                        if archivo == "stock_inicial.csv":

                            #Verifico que la cantidad sea mayor a 0
                            if cantidad < 0:
                                errores.append([componente, cantidad])

                            #Verifico que el componente no este repetido
                            elif componente in stock:
                                errores.append([componente, cantidad])

                            #Si los datos son correctos los guardo en el diccionario
                            else:
                                stock[componente] = cantidad

                        #Si es el archivo de movimientos guardo el componente y la cantidad en la lista
                        else:
                            movimientos.append([componente, cantidad])

                    #Si la cantidad no es un valor entero guardo el componente y la cantidad como error
                    except ValueError:
                        errores.append([componente, cantidad])

                #Si la linea no tiene dos datos guardo la linea como formato incorrecto
                else:
                    errores.append([linea.strip(), "Formato incorrecto"])

            #Para que no lea la primera linea del archivo
            i = i + 1

    #Devuelvo los datos correspondientes al archivo leido junto con sus errores
    if archivo == "stock_inicial.csv":
        return stock, errores
    else:
        return movimientos, errores


#Esta funcion guarda las cantidades actualizadas en un archivo nuevo
def stock_actualizado(stock):
    with open("stock_actualizado.csv", "w") as archivo:
        #Escribo los titulos de las columnas
        archivo.write("Componente,Cantidad\n")

        #Recorro todos los componentes del diccionario
        for componente in stock:
            cantidad = stock[componente]

            #Escribo el componente y su cantidad en el archivo
            archivo.write(componente + "," + str(cantidad) + "\n")

#Esta funcion guarda en un archivo los componentes que tienen menos de 10 unidades
def alerta_compras(avisos):
    with open("alertas_compras.txt", "w") as archivo:
        archivo.write("Componentes con stock menor de 10:\n")

        #Verifico si hay componentes con poco stock
        if len(avisos) == 0:
            archivo.write("No hay componentes con stock menor de 10.\n")

        else:
            #Recorro los componentes que tienen poco stock
            for componente in avisos:
                cantidad = avisos[componente]
                archivo.write(componente + ":" + str(cantidad) + "\n") #Escribo el componente y su cantidad en el archivo


#Esta funcion guarda los errores del inventario y los movimientos en dos archivos separados
def errores(error_inventario, error_movimientos):
    #Creo el archivo para guardar los errores del inventario
    with open("error_de_inventario.csv", "w") as archivo:
        archivo.write("Componente,Cantidad\n")
        #Recorro todos los errores del inventario
        for error in error_inventario:
            archivo.write(str(error[0]) + "," + str(error[1]) + "\n")

    #Creo el archivo para guardar los errores de los movimientos
    with open("error_de_movimientos.csv", "w") as archivo:
        archivo.write("Componente,Movimiento\n")

        #Recorro todos los errores de los movimientos
        for error in error_movimientos:
            archivo.write(str(error[0]) + "," + str(error[1]) + "\n")