namespace DijkstraConsola;

/// <summary>
/// Contiene la implementacion del algoritmo de Dijkstra para rutas mas cortas.
/// </summary>
public class Dijkstra
{
    private readonly Grafo _grafo;

    /// <summary>
    /// Crea el servicio de Dijkstra asociado a un grafo.
    /// </summary>
    /// <param name="grafo">Grafo sobre el cual se calcularan las rutas minimas.</param>
    public Dijkstra(Grafo grafo)
    {
        _grafo = grafo;
    }

    /// <summary>
    /// Ejecuta Dijkstra desde un nodo origen hacia todos los demas nodos.
    /// </summary>
    /// <param name="nombreOrigen">Nombre del nodo desde donde se inicia el calculo.</param>
    /// <returns>Objeto con distancias, predecesores e indice del origen.</returns>
    public ResultadoDijkstra Ejecutar(string nombreOrigen)
    {
        int cantidadNodos = _grafo.Nodos.Count;
        int indiceOrigen = _grafo.ObtenerIndice(nombreOrigen);
        int[,] matrizCostos = _grafo.ConstruirMatrizCostos();

        int[] distancias = new int[cantidadNodos];
        int[] predecesores = new int[cantidadNodos];
        bool[] visitados = new bool[cantidadNodos];

        for (int indice = 0; indice < cantidadNodos; indice++)
        {
            distancias[indice] = Grafo.Infinito;
            predecesores[indice] = -1;
            visitados[indice] = false;
        }

        distancias[indiceOrigen] = 0;

        for (int paso = 0; paso < cantidadNodos - 1; paso++)
        {
            int indiceActual = ObtenerNodoNoVisitadoConMenorDistancia(distancias, visitados);

            if (indiceActual == -1)
            {
                break;
            }

            visitados[indiceActual] = true;

            for (int vecino = 0; vecino < cantidadNodos; vecino++)
            {
                bool existeArista = matrizCostos[indiceActual, vecino] != Grafo.Infinito;
                bool puedeMejorarDistancia = distancias[indiceActual] + matrizCostos[indiceActual, vecino] < distancias[vecino];

                if (!visitados[vecino] && existeArista && distancias[indiceActual] != Grafo.Infinito && puedeMejorarDistancia)
                {
                    distancias[vecino] = distancias[indiceActual] + matrizCostos[indiceActual, vecino];
                    predecesores[vecino] = indiceActual;
                }
            }
        }

        return new ResultadoDijkstra(indiceOrigen, distancias, predecesores);
    }

    /// <summary>
    /// Reconstruye la ruta desde el origen hasta el nodo destino usando el arreglo de predecesores.
    /// </summary>
    /// <param name="resultado">Resultado generado por el algoritmo.</param>
    /// <param name="indiceDestino">Indice del nodo destino.</param>
    /// <returns>Lista con los nombres de los nodos que forman la ruta.</returns>
    public List<string> ObtenerRuta(ResultadoDijkstra resultado, int indiceDestino)
    {
        List<string> ruta = new();

        if (resultado.Distancias[indiceDestino] == Grafo.Infinito)
        {
            return ruta;
        }

        int indiceActual = indiceDestino;

        while (indiceActual != -1)
        {
            ruta.Insert(0, _grafo.Nodos[indiceActual].Nombre);
            indiceActual = resultado.Predecesores[indiceActual];
        }

        return ruta;
    }

    /// <summary>
    /// Muestra todas las distancias minimas y sus rutas desde el nodo origen.
    /// </summary>
    /// <param name="nombreOrigen">Nombre del nodo origen.</param>
    public void MostrarResultado(string nombreOrigen)
    {
        ResultadoDijkstra resultado = Ejecutar(nombreOrigen);
        string nombreOrigenReal = _grafo.Nodos[resultado.IndiceOrigen].Nombre;

        Console.WriteLine($"\nDistancias minimas desde el nodo {nombreOrigenReal}:");

        for (int indice = 0; indice < _grafo.Nodos.Count; indice++)
        {
            string nombreDestino = _grafo.Nodos[indice].Nombre;

            if (resultado.Distancias[indice] == Grafo.Infinito)
            {
                Console.WriteLine($"{nombreOrigenReal} -> {nombreDestino} = INF | Ruta: No existe ruta");
                continue;
            }

            List<string> ruta = ObtenerRuta(resultado, indice);
            Console.WriteLine($"{nombreOrigenReal} -> {nombreDestino} = {resultado.Distancias[indice]} | Ruta: {string.Join(" -> ", ruta)}");
        }
    }

    /// <summary>
    /// Muestra la distancia minima y la ruta entre un origen y un destino especifico.
    /// </summary>
    /// <param name="nombreOrigen">Nombre del nodo origen.</param>
    /// <param name="nombreDestino">Nombre del nodo destino.</param>
    public void MostrarRutaEspecifica(string nombreOrigen, string nombreDestino)
    {
        ResultadoDijkstra resultado = Ejecutar(nombreOrigen);
        int indiceDestino = _grafo.ObtenerIndice(nombreDestino);
        string nombreOrigenReal = _grafo.Nodos[resultado.IndiceOrigen].Nombre;
        string nombreDestinoReal = _grafo.Nodos[indiceDestino].Nombre;

        Console.WriteLine($"\nRuta solicitada de {nombreOrigenReal} hacia {nombreDestinoReal}:");

        if (resultado.Distancias[indiceDestino] == Grafo.Infinito)
        {
            Console.WriteLine($"{nombreOrigenReal} -> {nombreDestinoReal} = INF | Ruta: No existe ruta");
            return;
        }

        List<string> ruta = ObtenerRuta(resultado, indiceDestino);
        Console.WriteLine($"{nombreOrigenReal} -> {nombreDestinoReal} = {resultado.Distancias[indiceDestino]} | Ruta: {string.Join(" -> ", ruta)}");
    }

    /// <summary>
    /// Busca el nodo no visitado que posee la distancia provisional mas pequena.
    /// </summary>
    /// <param name="distancias">Distancias calculadas hasta el momento.</param>
    /// <param name="visitados">Indicador de nodos ya procesados.</param>
    /// <returns>Indice del nodo seleccionado, o -1 si no queda ninguno alcanzable.</returns>
    private static int ObtenerNodoNoVisitadoConMenorDistancia(int[] distancias, bool[] visitados)
    {
        int distanciaMinima = Grafo.Infinito;
        int indiceMinimo = -1;

        for (int indice = 0; indice < distancias.Length; indice++)
        {
            if (!visitados[indice] && distancias[indice] <= distanciaMinima)
            {
                distanciaMinima = distancias[indice];
                indiceMinimo = indice;
            }
        }

        return indiceMinimo;
    }
}

/// <summary>
/// Agrupa los datos resultantes de ejecutar el algoritmo de Dijkstra.
/// </summary>
/// <param name="IndiceOrigen">Indice del nodo origen dentro del grafo.</param>
/// <param name="Distancias">Distancia minima desde el origen hacia cada nodo.</param>
/// <param name="Predecesores">Nodo anterior usado para reconstruir cada ruta.</param>
public record ResultadoDijkstra(int IndiceOrigen, int[] Distancias, int[] Predecesores);
