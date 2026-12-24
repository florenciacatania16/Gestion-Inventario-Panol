# Esta funcion arma una lista con los componentes que tuvieron error en el stock inicial y que por eso no quedaron registrados en el stock
def componentes_bloqueados(stock, error_inventario):
    bloqueados = []

    for error in error_inventario:
        #Se usa para obtener el nombre del componente 
        componente = error[0]

        #verifico si el componente no esta en el stock
        if componente not in stock:
            bloqueados.append(componente)

    return bloqueados


#Esta funcion actualiza las cantidades del stock segun los ingresos y retiros
def actualizar_stock(stock, movimientos, error_movimientos, bloqueados):
    for movimiento in movimientos:
        componente = movimiento[0]
        cantidad = movimiento[1]

        #Si el componente ya existe sumo o resto la cantidad del movimiento
        if componente in stock:
            nueva_cantidad = stock[componente] + cantidad

            #Si la cantidad queda negativa aviso y guardo el movimiento como error
            if nueva_cantidad < 0:
                print("No hay suficiente stock para realizar el retiro de: ", componente)

                error_movimientos.append([componente, cantidad])

            else:
                stock[componente] = nueva_cantidad

                #Si se queda sin unidades le aviso al usuario
                if nueva_cantidad == 0:
                    print("El componente se quedó sin stock: ", componente)

        else:
            #Si estaba bloqueado no permito hacer el movimiento
            if componente in bloqueados:
                error_movimientos.append([componente, cantidad])

            #Si es un ingreso de un componente nuevo lo agrego al stock
            elif cantidad > 0:
                stock[componente] = cantidad

            #Si quiere retirar un componente que no existe guardo el error
            else:
                print("No se puede retirar un componente que no está registrado: ", componente)

                error_movimientos.append([componente, cantidad])

    return stock


#Esta funcion guarda los componentes que tienen menos de 10 unidades
def stock_critico(stock):
    limite = 10
    avisos = {}

    for componente in stock:
        cantidad = stock[componente]

        if cantidad < limite:
            avisos[componente] = cantidad

    return avisos