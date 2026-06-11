namespace DijkstraConsola;

/// <summary>
/// Representa un nodo o vertice dentro del grafo.
/// </summary>
public class Nodo
{
    /// <summary>
    /// Nombre unico del nodo. Ejemplo: A, B, C, D.
    /// </summary>
    public string Nombre { get; }

    /// <summary>
    /// Crea un nodo con el nombre recibido.
    /// </summary>
    /// <param name="nombre">Nombre que identificara al nodo.</param>
    public Nodo(string nombre)
    {
        Nombre = nombre.Trim();
    }

    /// <summary>
    /// Devuelve el nombre del nodo cuando se imprime el objeto.
    /// </summary>
    public override string ToString()
    {
        return Nombre;
    }
}
