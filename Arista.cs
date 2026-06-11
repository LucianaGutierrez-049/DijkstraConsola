namespace DijkstraConsola;

/// <summary>
/// Representa una conexion dirigida entre dos nodos con un peso positivo.
/// </summary>
public class Arista
{
    /// <summary>
    /// Nodo desde donde parte la arista.
    /// </summary>
    public Nodo Origen { get; }

    /// <summary>
    /// Nodo al que llega la arista.
    /// </summary>
    public Nodo Destino { get; }

    /// <summary>
    /// Costo, distancia o peso asociado a la arista.
    /// </summary>
    public int Peso { get; }

    /// <summary>
    /// Crea una arista dirigida desde un nodo origen hacia un nodo destino.
    /// </summary>
    /// <param name="origen">Nodo de salida.</param>
    /// <param name="destino">Nodo de llegada.</param>
    /// <param name="peso">Peso positivo de la arista.</param>
    public Arista(Nodo origen, Nodo destino, int peso)
    {
        Origen = origen;
        Destino = destino;
        Peso = peso;
    }

    /// <summary>
    /// Devuelve una representacion legible de la arista.
    /// </summary>
    public override string ToString()
    {
        return $"{Origen.Nombre} -> {Destino.Nombre} = {Peso}";
    }
}
