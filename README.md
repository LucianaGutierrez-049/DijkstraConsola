# Proyecto: Algoritmo de Dijkstra en C#

Aplicacion en C# (.NET Windows Forms) que implementa desde cero el algoritmo de Dijkstra para calcular rutas mas cortas en un grafo dirigido con pesos positivos.

## Estructura del proyecto

```text
DijkstraConsola.csproj
Program.cs
MainForm.cs
Nodo.cs
Arista.cs
Grafo.cs
Dijkstra.cs
.vscode/tasks.json
.vscode/launch.json
README.md
```

## Requisitos

- Visual Studio Code.
- Extension C# Dev Kit o C# para VS Code.
- SDK de .NET instalado.

Puedes verificar el SDK con:

```bash
dotnet --version
```

## Como ejecutar en Visual Studio Code

1. Abre Visual Studio Code.
2. Selecciona `File > Open Folder`.
3. Abre la carpeta donde esta este proyecto.
4. Abre una terminal integrada con `Terminal > New Terminal`.
5. Ejecuta:

```bash
& "C:\Program Files\dotnet\dotnet.exe" restore
& "C:\Program Files\dotnet\dotnet.exe" run
```

Tambien puedes presionar `F5` en Visual Studio Code para depurar usando la configuracion incluida en `.vscode/launch.json`.

## Interfaz del programa

La ventana permite:

- Agregar nodos.
- Agregar aristas con origen, destino y peso.
- Ver la lista de aristas.
- Ver la matriz de costos.
- Seleccionar origen y destino.
- Ejecutar Dijkstra y ver las rutas encontradas.

## Ejemplo de prueba con nodos numericos

Nodos:

```text
1
2
3
4
5
6
7
```

Aristas:

```text
1 -> 2 = 10
1 -> 3 = 18
2 -> 3 = 6
2 -> 5 = 3
3 -> 4 = 3
3 -> 6 = 20
4 -> 3 = 2
4 -> 7 = 2
5 -> 4 = 6
5 -> 7 = 10
7 -> 3 = 10
7 -> 6 = 5
```

Al ejecutar Dijkstra desde el nodo `1`, el resultado esperado es:

```text
1 -> 1 = 0
1 -> 2 = 10
1 -> 3 = 16
1 -> 4 = 19
1 -> 5 = 13
1 -> 6 = 26
1 -> 7 = 21
```

Las rutas correspondientes son:

```text
1 -> 1: 1
1 -> 2: 1 -> 2
1 -> 3: 1 -> 2 -> 3
1 -> 4: 1 -> 2 -> 5 -> 4
1 -> 5: 1 -> 2 -> 5
1 -> 6: 1 -> 2 -> 5 -> 4 -> 7 -> 6
1 -> 7: 1 -> 2 -> 5 -> 4 -> 7
```
