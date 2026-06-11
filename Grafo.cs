namespace DijkstraConsola;

/// <summary>
/// Administra los nodos, las aristas y la matriz de costos del grafo.
/// </summary>
public class Grafo
{
    /// <summary>
    /// Valor usado para indicar que no existe conexion directa entre dos nodos.
    /// Se usa un valor grande para evitar desbordamientos al sumar distancias.
    /// </summary>
    public const int Infinito = int.MaxValue / 4;

    private readonly List<Nodo> _nodos = new();
    private readonly List<Arista> _aristas = new();

    /// <summary>
    /// Lista de nodos del grafo expuesta solo para lectura.
    /// </summary>
    public IReadOnlyList<Nodo> Nodos => _nodos;

    /// <summary>
    /// Lista de aristas del grafo expuesta solo para lectura.
    /// </summary>
    public IReadOnlyList<Arista> Aristas => _aristas;

    /// <summary>
    /// Agrega un nuevo nodo si el nombre no existe previamente.
    /// </summary>
    /// <param name="nombre">Nombre unico del nodo.</param>
    /// <returns>True si el nodo fue agregado; false si el nombre ya existia.</returns>
    public bool AgregarNodo(string nombre)
    {
        nombre = nombre.Trim();

        if (ExisteNodo(nombre))
        {
            return false;
        }

        _nodos.Add(new Nodo(nombre));
        return true;
    }

    /// <summary>
    /// Agrega una arista dirigida entre dos nodos existentes.
    /// </summary>
    /// <param name="nombreOrigen">Nombre del nodo origen.</param>
    /// <param name="nombreDestino">Nombre del nodo destino.</param>
    /// <param name="peso">Peso positivo de la arista.</param>
    /// <returns>True si la arista fue agregada; false si no fue posible agregarla.</returns>
    public bool AgregarArista(string nombreOrigen, string nombreDestino, int peso)
    {
        Nodo? origen = ObtenerNodo(nombreOrigen);
        Nodo? destino = ObtenerNodo(nombreDestino);

        if (origen is null || destino is null || peso <= 0)
        {
            return false;
        }

        Arista? aristaExistente = _aristas.FirstOrDefault(arista =>
            arista.Origen.Nombre.Equals(origen.Nombre, StringComparison.OrdinalIgnoreCase) &&
            arista.Destino.Nombre.Equals(destino.Nombre, StringComparison.OrdinalIgnoreCase));

        if (aristaExistente is not null)
        {
            _aristas.Remove(aristaExistente);
        }

        _aristas.Add(new Arista(origen, destino, peso));
        return true;
    }

    /// <summary>
    /// Busca un nodo por nombre sin distinguir entre mayusculas y minusculas.
    /// </summary>
    /// <param name="nombre">Nombre del nodo a buscar.</param>
    /// <returns>El nodo encontrado o null si no existe.</returns>
    public Nodo? ObtenerNodo(string nombre)
    {
        return _nodos.FirstOrDefault(nodo =>
            nodo.Nombre.Equals(nombre.Trim(), StringComparison.OrdinalIgnoreCase));
    }

    /// <summary>
    /// Verifica si existe un nodo con el nombre indicado.
    /// </summary>
    /// <param name="nombre">Nombre del nodo a consultar.</param>
    /// <returns>True si existe; false en caso contrario.</returns>
    public bool ExisteNodo(string nombre)
    {
        return ObtenerNodo(nombre) is not null;
    }

    /// <summary>
    /// Elimina todos los nodos y aristas del grafo.
    /// </summary>
    public void Limpiar()
    {
        _aristas.Clear();
        _nodos.Clear();
    }

    /// <summary>
    /// Construye una matriz de costos a partir de los nodos y aristas actuales.
    /// </summary>
    /// <returns>Matriz de adyacencia donde cada posicion contiene el costo directo.</returns>
    public int[,] ConstruirMatrizCostos()
    {
        int cantidadNodos = _nodos.Count;
        int[,] matriz = new int[cantidadNodos, cantidadNodos];

        for (int fila = 0; fila < cantidadNodos; fila++)
        {
            for (int columna = 0; columna < cantidadNodos; columna++)
            {
                matriz[fila, columna] = fila == columna ? 0 : Infinito;
            }
        }

        foreach (Arista arista in _aristas)
        {
            int indiceOrigen = ObtenerIndice(arista.Origen.Nombre);
            int indiceDestino = ObtenerIndice(arista.Destino.Nombre);
            matriz[indiceOrigen, indiceDestino] = arista.Peso;
        }

        return matriz;
    }

    /// <summary>
    /// Obtiene la posicion de un nodo dentro de la lista interna.
    /// </summary>
    /// <param name="nombre">Nombre del nodo.</param>
    /// <returns>Indice del nodo, o -1 si no existe.</returns>
    public int ObtenerIndice(string nombre)
    {
        return _nodos.FindIndex(nodo =>
            nodo.Nombre.Equals(nombre.Trim(), StringComparison.OrdinalIgnoreCase));
    }

    /// <summary>
    /// Muestra en consola los nodos, aristas y matriz de costos del grafo.
    /// </summary>
    public void MostrarGrafo()
    {
        if (_nodos.Count == 0)
        {
            Console.WriteLine("El grafo no tiene nodos registrados.");
            return;
        }

        Console.WriteLine("\nNodos:");
        foreach (Nodo nodo in _nodos)
        {
            Console.WriteLine($"- {nodo.Nombre}");
        }

        Console.WriteLine("\nAristas:");
        if (_aristas.Count == 0)
        {
            Console.WriteLine("No hay aristas registradas.");
        }
        else
        {
            foreach (Arista arista in _aristas)
            {
                Console.WriteLine($"- {arista}");
            }
        }

        MostrarMatrizCostos();
    }

    /// <summary>
    /// Imprime la matriz de costos con encabezados para facilitar su lectura.
    /// </summary>
    public void MostrarMatrizCostos()
    {
        int[,] matriz = ConstruirMatrizCostos();

        Console.WriteLine("\nMatriz de costos:");
        Console.Write("       ");

        foreach (Nodo nodo in _nodos)
        {
            Console.Write($"{nodo.Nombre,8}");
        }

        Console.WriteLine();

        for (int fila = 0; fila < _nodos.Count; fila++)
        {
            Console.Write($"{_nodos[fila].Nombre,7}");

            for (int columna = 0; columna < _nodos.Count; columna++)
            {
                string valor = matriz[fila, columna] == Infinito ? "INF" : matriz[fila, columna].ToString();
                Console.Write($"{valor,8}");
            }

            Console.WriteLine();
        }
    }
}
