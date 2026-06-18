# Simulador de Grafos con Dijkstra y Floyd-Warshall

Proyecto en Python para Visual Studio Code con interfaz grafica usando Tkinter.

## Requisitos

- Python 3 instalado.
- Visual Studio Code.
- Tkinter disponible. En Windows normalmente viene incluido con Python.

## Ejecutar

Abre la terminal en esta carpeta y ejecuta:

```powershell
python main.py
```

Si PowerShell muestra que `python` no se reconoce como comando, instala Python desde `python.org` o desde Microsoft Store y marca la opcion `Add python.exe to PATH` durante la instalacion. Luego cierra y vuelve a abrir Visual Studio Code.

## Funciones

- Crear nodos haciendo clic en el Canvas.
- Mover nodos arrastrandolos con el mouse.
- Mostrar cada nodo como circulo numerado.
- Crear aristas dirigidas seleccionando dos nodos.
- Pedir el peso de cada arista con un cuadro de dialogo.
- Validar pesos positivos.
- Dibujar aristas como flechas.
- Mostrar el peso encima de cada flecha.
- Elegir el nodo inicial.
- Elegir el metodo de calculo: Dijkstra o Floyd-Warshall.
- Calcular caminos minimos desde el nodo inicial hacia todos los destinos.
- Generar automaticamente un grafo indicando cuántos nodos y cuántas aristas quieres.
- Con Dijkstra, explicar la seleccion de nodos con menor distancia acumulada y predecesores.
- Con Floyd-Warshall, calcular la matriz completa internamente y mostrar solo los caminos que parten del nodo inicial.
- Mostrar una tabla con `Nodo inicial`, `Nodo destino`, `Distancia minima`, `Ruta mas corta` y `Funcionamiento del camino corto`.
- La tabla tambien muestra la `Suma de pesos` del camino encontrado.
- La tabla muestra el tiempo de ejecucion del algoritmo en milisegundos.
- Mostrar una tarjeta de respuesta con la ruta mas corta general desde el nodo inicial.
- Mostrar automaticamente la ruta mas corta encontrada, sin necesidad de seleccionar una fila.
- Al seleccionar una fila, mostrar la ruta seleccionada y resaltarla individualmente.
- Panel de resultados con desplazamiento vertical, tabla con scroll y cuadro de detalle para leer la explicacion completa.
- Boton para reiniciar resultados sin borrar el grafo.
- Boton para comparar Dijkstra vs Floyd-Warshall desde el mismo nodo inicial.
- Boton para ver la matriz completa de Floyd-Warshall.
- Seleccionar una fila de la tabla para resaltar solamente esa ruta especifica.
- Limpiar el grafo y construir uno nuevo libremente.
- Dibujar aristas dirigidas como curvas tipo parabola para reducir superposiciones.

## Clases

- `Nodo`
- `Arista`
- `Grafo`
- `SimuladorGrafos`

## Uso

1. Presiona `Modo agregar nodo`.
2. Haz clic en el Canvas para crear nodos.
3. Para mover un nodo, mantenlo presionado y arrastralo.
4. Presiona `Modo agregar arista`.
5. Haz clic en el nodo origen y luego en el nodo destino.
6. Ingresa un peso positivo.
7. Opcionalmente, indica cantidad de nodos y aristas y presiona `Generar grafo aleatorio`.
8. Selecciona el nodo inicial.
9. Selecciona `Dijkstra` o `Floyd-Warshall`.
10. Presiona `Calcular caminos mas cortos`.
11. Revisa la tabla de resultados, tiempo de ejecucion, suma de pesos y explicacion de cada ruta.
12. Usa `Comparar Dijkstra vs Floyd-Warshall` para contrastar los metodos.
13. Usa `Ver matriz Floyd-Warshall` para revisar la matriz completa.
14. Selecciona una fila para resaltar el camino correspondiente.
