
# Gestión de Inventario de Pañol de Electrónica

## Descripción

Este proyecto consiste en un sistema de gestión de inventario desarrollado en Python para administrar el stock de componentes electrónicos de un pañol.

El programa procesa los archivos de stock inicial y movimientos semanales, actualiza las cantidades disponibles, detecta errores, genera alertas de compra y representa gráficamente los componentes con menor stock.

## Funcionalidades

- Lectura de archivos CSV.
- Validación de los datos ingresados.
- Actualización del stock mediante ingresos y retiros.
- Registro de errores de inventario y movimientos.
- Bloqueo de componentes con errores en el stock inicial.
- Control de retiros que superan el stock disponible.
- Generación de alertas para componentes con menos de 10 unidades.
- Visualización gráfica de los cinco componentes con menor stock.

## Organización del proyecto

| Archivo | Descripción |
|---|---|
| `principal.py` | Coordina la ejecución del programa. |
| `archivos.py` | Gestiona la lectura y escritura de archivos. |
| `inventario.py` | Contiene las funciones de gestión y control del stock. |
| `reportes.py` | Contiene las funciones de ordenamiento, visualización y aviso de componentes bloqueados. |
| `stock_inicial.csv` | Contiene las cantidades iniciales de los componentes. |
| `movimientos_semana.csv` | Contiene los ingresos y retiros de componentes. |
| `diagrama_de_flujo.drawio` | Representa la lógica de funcionamiento del programa. |

## Requisitos

- Python 3.
- Biblioteca Matplotlib.

Para instalar Matplotlib:

```bash
pip install matplotlib
```

## Ejecución

Descargar los archivos del repositorio y guardarlos en una misma carpeta.

Desde la terminal, ejecutar:

```bash
python principal.py
```

## Archivos generados

Al ejecutar el programa se generan automáticamente los siguientes archivos:

| Archivo | Contenido |
|---|---|
| `stock_actualizado.csv` | Inventario actualizado. |
| `alertas_compras.txt` | Componentes con stock inferior a 10 unidades. |
| `error_de_inventario.csv` | Registros incorrectos del stock inicial. |
| `error_de_movimientos.csv` | Movimientos rechazados durante el procesamiento. |

Además, se muestra un gráfico de barras con los cinco componentes de menor stock.

## Diagrama de flujo

El diagrama de flujo se encuentra disponible en el archivo [diagrama_de_flujo.drawio](diagrama_de_flujo.drawio) y puede visualizarse y editarse mediante [Draw.io](https://app.diagrams.net/).

## Tecnologías utilizadas

- Python
- Matplotlib
- Archivos CSV
- Draw.io

## Contexto académico

Proyecto académico grupal desarrollado para la gestión de inventario de un pañol de electrónica.
