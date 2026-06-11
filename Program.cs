namespace DijkstraConsola;

/// <summary>
/// Punto de entrada de la aplicacion con interfaz grafica Windows Forms.
/// </summary>
internal static class Program
{
    /// <summary>
    /// Metodo principal. Inicializa la configuracion visual y abre el formulario.
    /// </summary>
    [STAThread]
    private static void Main()
    {
        ApplicationConfiguration.Initialize();
        Application.Run(new MainForm());
    }
}
