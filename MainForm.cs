namespace DijkstraConsola;

/// <summary>
/// Formulario principal que permite administrar el grafo y ejecutar Dijkstra.
/// </summary>
public class MainForm : Form
{
    private readonly Grafo _grafo = new();

    private readonly TextBox _txtNodo = new();
    private readonly TextBox _txtPeso = new();
    private readonly ComboBox _cmbOrigenArista = new();
    private readonly ComboBox _cmbDestinoArista = new();
    private readonly ComboBox _cmbOrigenDijkstra = new();
    private readonly ComboBox _cmbDestinoDijkstra = new();
    private readonly ListBox _lstAristas = new();
    private readonly DataGridView _tablaMatriz = new();
    private readonly Panel _panelGrafo = new();
    private readonly TextBox _txtResultado = new();

    /// <summary>
    /// Construye el formulario y prepara todos los controles de la interfaz.
    /// </summary>
    public MainForm()
    {
        Text = "Algoritmo de Dijkstra - Ruta mas corta";
        StartPosition = FormStartPosition.CenterScreen;
        MinimumSize = new Size(1100, 720);
        BackColor = Color.FromArgb(245, 247, 250);
        Font = new Font("Segoe UI", 10F);

        CrearInterfaz();
        CargarEjemplo();
        ActualizarInterfaz();
    }

    /// <summary>
    /// Crea los paneles, etiquetas, entradas, botones y tablas de la ventana.
    /// </summary>
    private void CrearInterfaz()
    {
        TableLayoutPanel principal = new()
        {
            Dock = DockStyle.Fill,
            ColumnCount = 2,
            RowCount = 1,
            Padding = new Padding(16),
        };

        principal.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 360));
        principal.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));

        Panel panelIzquierdo = CrearPanelSeccion();
        panelIzquierdo.Dock = DockStyle.Fill;

        Panel panelDerecho = CrearPanelSeccion();
        panelDerecho.Dock = DockStyle.Fill;

        principal.Controls.Add(panelIzquierdo, 0, 0);
        principal.Controls.Add(panelDerecho, 1, 0);
        Controls.Add(principal);

        CrearPanelEntrada(panelIzquierdo);
        CrearPanelResultados(panelDerecho);
    }

    /// <summary>
    /// Crea el panel lateral con los controles para agregar nodos, aristas y ejecutar el algoritmo.
    /// </summary>
    /// <param name="contenedor">Panel donde se agregaran los controles.</param>
    private void CrearPanelEntrada(Panel contenedor)
    {
        Label titulo = CrearTitulo("Grafo dirigido");
        titulo.Location = new Point(18, 18);
        contenedor.Controls.Add(titulo);

        Label lblNodo = CrearEtiqueta("Nuevo nodo");
        lblNodo.Location = new Point(20, 70);
        contenedor.Controls.Add(lblNodo);

        _txtNodo.Location = new Point(20, 96);
        _txtNodo.Width = 205;
        contenedor.Controls.Add(_txtNodo);

        Button btnAgregarNodo = CrearBoton("Agregar nodo");
        btnAgregarNodo.Location = new Point(235, 94);
        btnAgregarNodo.Click += (_, _) => AgregarNodo();
        contenedor.Controls.Add(btnAgregarNodo);

        Label lblArista = CrearSubtitulo("Agregar arista");
        lblArista.Location = new Point(20, 145);
        contenedor.Controls.Add(lblArista);

        Label lblOrigen = CrearEtiqueta("Origen");
        lblOrigen.Location = new Point(20, 185);
        contenedor.Controls.Add(lblOrigen);

        _cmbOrigenArista.Location = new Point(20, 212);
        _cmbOrigenArista.Width = 145;
        _cmbOrigenArista.DropDownStyle = ComboBoxStyle.DropDownList;
        contenedor.Controls.Add(_cmbOrigenArista);

        Label lblDestino = CrearEtiqueta("Destino");
        lblDestino.Location = new Point(185, 185);
        contenedor.Controls.Add(lblDestino);

        _cmbDestinoArista.Location = new Point(185, 212);
        _cmbDestinoArista.Width = 145;
        _cmbDestinoArista.DropDownStyle = ComboBoxStyle.DropDownList;
        contenedor.Controls.Add(_cmbDestinoArista);

        Label lblPeso = CrearEtiqueta("Peso");
        lblPeso.Location = new Point(20, 252);
        contenedor.Controls.Add(lblPeso);

        _txtPeso.Location = new Point(20, 280);
        _txtPeso.Width = 145;
        contenedor.Controls.Add(_txtPeso);

        Button btnAgregarArista = CrearBoton("Agregar arista");
        btnAgregarArista.Location = new Point(185, 278);
        btnAgregarArista.Width = 145;
        btnAgregarArista.Click += (_, _) => AgregarArista();
        contenedor.Controls.Add(btnAgregarArista);

        Label lblListaAristas = CrearSubtitulo("Aristas registradas");
        lblListaAristas.Location = new Point(20, 330);
        contenedor.Controls.Add(lblListaAristas);

        _lstAristas.Location = new Point(20, 365);
        _lstAristas.Size = new Size(310, 120);
        contenedor.Controls.Add(_lstAristas);

        Label lblDijkstra = CrearSubtitulo("Ejecutar Dijkstra");
        lblDijkstra.Location = new Point(20, 505);
        contenedor.Controls.Add(lblDijkstra);

        Label lblOrigenDijkstra = CrearEtiqueta("Origen");
        lblOrigenDijkstra.Location = new Point(20, 545);
        contenedor.Controls.Add(lblOrigenDijkstra);

        _cmbOrigenDijkstra.Location = new Point(20, 572);
        _cmbOrigenDijkstra.Width = 145;
        _cmbOrigenDijkstra.DropDownStyle = ComboBoxStyle.DropDownList;
        contenedor.Controls.Add(_cmbOrigenDijkstra);

        Label lblDestinoDijkstra = CrearEtiqueta("Destino");
        lblDestinoDijkstra.Location = new Point(185, 545);
        contenedor.Controls.Add(lblDestinoDijkstra);

        _cmbDestinoDijkstra.Location = new Point(185, 572);
        _cmbDestinoDijkstra.Width = 145;
        _cmbDestinoDijkstra.DropDownStyle = ComboBoxStyle.DropDownList;
        contenedor.Controls.Add(_cmbDestinoDijkstra);

        Button btnEjecutar = CrearBoton("Ejecutar Dijkstra");
        btnEjecutar.Location = new Point(20, 620);
        btnEjecutar.Width = 145;
        btnEjecutar.Click += (_, _) => EjecutarDijkstra();
        contenedor.Controls.Add(btnEjecutar);

        Button btnLimpiar = CrearBotonSecundario("Limpiar grafo");
        btnLimpiar.Location = new Point(185, 620);
        btnLimpiar.Width = 145;
        btnLimpiar.Click += (_, _) => LimpiarGrafo();
        contenedor.Controls.Add(btnLimpiar);
    }

    /// <summary>
    /// Crea el panel derecho con matriz de costos y resultados.
    /// </summary>
    /// <param name="contenedor">Panel donde se agregaran los resultados.</param>
    private void CrearPanelResultados(Panel contenedor)
    {
        Label tituloGrafo = CrearTitulo("Imagen del grafo");
        tituloGrafo.Location = new Point(18, 18);
        contenedor.Controls.Add(tituloGrafo);

        _panelGrafo.Location = new Point(20, 64);
        _panelGrafo.Size = new Size(660, 330);
        _panelGrafo.BackColor = Color.FromArgb(250, 252, 255);
        _panelGrafo.BorderStyle = BorderStyle.FixedSingle;
        _panelGrafo.Paint += PanelGrafoPaint;
        contenedor.Controls.Add(_panelGrafo);

        Label tituloMatriz = CrearTitulo("Matriz de costos");
        tituloMatriz.Location = new Point(18, 410);
        contenedor.Controls.Add(tituloMatriz);

        _tablaMatriz.Location = new Point(20, 455);
        _tablaMatriz.Size = new Size(660, 105);
        _tablaMatriz.AllowUserToAddRows = false;
        _tablaMatriz.AllowUserToDeleteRows = false;
        _tablaMatriz.ReadOnly = true;
        _tablaMatriz.RowHeadersWidth = 80;
        _tablaMatriz.AutoSizeColumnsMode = DataGridViewAutoSizeColumnsMode.Fill;
        _tablaMatriz.BackgroundColor = Color.White;
        contenedor.Controls.Add(_tablaMatriz);

        Label tituloResultado = CrearTitulo("Resultado");
        tituloResultado.Location = new Point(18, 575);
        contenedor.Controls.Add(tituloResultado);

        _txtResultado.Location = new Point(20, 615);
        _txtResultado.Size = new Size(660, 50);
        _txtResultado.Multiline = true;
        _txtResultado.ReadOnly = true;
        _txtResultado.ScrollBars = ScrollBars.Vertical;
        _txtResultado.Font = new Font("Consolas", 10F);
        _txtResultado.BackColor = Color.White;
        contenedor.Controls.Add(_txtResultado);
    }

    /// <summary>
    /// Agrega un nodo validando que el nombre no este vacio ni repetido.
    /// </summary>
    private void AgregarNodo()
    {
        string nombre = _txtNodo.Text.Trim();

        if (string.IsNullOrWhiteSpace(nombre))
        {
            MostrarAdvertencia("Ingrese el nombre del nodo.");
            return;
        }

        if (!_grafo.AgregarNodo(nombre))
        {
            MostrarAdvertencia("Ya existe un nodo con ese nombre.");
            return;
        }

        _txtNodo.Clear();
        ActualizarInterfaz();
    }

    /// <summary>
    /// Agrega una arista dirigida validando origen, destino y peso positivo.
    /// </summary>
    private void AgregarArista()
    {
        if (_cmbOrigenArista.SelectedItem is null || _cmbDestinoArista.SelectedItem is null)
        {
            MostrarAdvertencia("Debe seleccionar origen y destino.");
            return;
        }

        if (!int.TryParse(_txtPeso.Text.Trim(), out int peso) || peso <= 0)
        {
            MostrarAdvertencia("El peso debe ser un numero entero mayor que cero.");
            return;
        }

        string origen = _cmbOrigenArista.SelectedItem.ToString() ?? string.Empty;
        string destino = _cmbDestinoArista.SelectedItem.ToString() ?? string.Empty;

        _grafo.AgregarArista(origen, destino, peso);
        _txtPeso.Clear();
        ActualizarInterfaz();
    }

    /// <summary>
    /// Ejecuta Dijkstra desde el nodo origen seleccionado y muestra las rutas calculadas.
    /// </summary>
    private void EjecutarDijkstra()
    {
        if (_cmbOrigenDijkstra.SelectedItem is null || _cmbDestinoDijkstra.SelectedItem is null)
        {
            MostrarAdvertencia("Seleccione nodo origen y nodo destino.");
            return;
        }

        string origen = _cmbOrigenDijkstra.SelectedItem.ToString() ?? string.Empty;
        string destino = _cmbDestinoDijkstra.SelectedItem.ToString() ?? string.Empty;
        int indiceDestino = _grafo.ObtenerIndice(destino);
        Dijkstra dijkstra = new(_grafo);
        ResultadoDijkstra resultado = dijkstra.Ejecutar(origen);

        List<string> lineas = new()
        {
            $"Distancias minimas desde el nodo {origen}:",
            string.Empty
        };

        for (int indice = 0; indice < _grafo.Nodos.Count; indice++)
        {
            string nombreDestino = _grafo.Nodos[indice].Nombre;

            if (resultado.Distancias[indice] == Grafo.Infinito)
            {
                lineas.Add($"{origen} -> {nombreDestino} = INF | Ruta: No existe ruta");
                continue;
            }

            List<string> ruta = dijkstra.ObtenerRuta(resultado, indice);
            lineas.Add($"{origen} -> {nombreDestino} = {resultado.Distancias[indice]} | Ruta: {string.Join(" -> ", ruta)}");
        }

        lineas.Add(string.Empty);
        lineas.Add($"Ruta solicitada de {origen} hacia {destino}:");

        if (resultado.Distancias[indiceDestino] == Grafo.Infinito)
        {
            lineas.Add($"{origen} -> {destino} = INF | Ruta: No existe ruta");
        }
        else
        {
            List<string> rutaDestino = dijkstra.ObtenerRuta(resultado, indiceDestino);
            lineas.Add($"{origen} -> {destino} = {resultado.Distancias[indiceDestino]} | Ruta: {string.Join(" -> ", rutaDestino)}");
        }

        _txtResultado.Text = string.Join(Environment.NewLine, lineas);
    }

    /// <summary>
    /// Reinicia el grafo cargando nuevamente el ejemplo de la guia.
    /// </summary>
    private void LimpiarGrafo()
    {
        _grafo.Limpiar();
        _txtResultado.Clear();
        ActualizarInterfaz();
    }

    /// <summary>
    /// Carga el ejemplo numerico mostrado en la guia.
    /// </summary>
    private void CargarEjemplo()
    {
        _grafo.AgregarNodo("1");
        _grafo.AgregarNodo("2");
        _grafo.AgregarNodo("3");
        _grafo.AgregarNodo("4");
        _grafo.AgregarNodo("5");
        _grafo.AgregarNodo("6");
        _grafo.AgregarNodo("7");

        _grafo.AgregarArista("1", "2", 10);
        _grafo.AgregarArista("1", "3", 18);
        _grafo.AgregarArista("2", "3", 6);
        _grafo.AgregarArista("2", "5", 3);
        _grafo.AgregarArista("3", "4", 3);
        _grafo.AgregarArista("3", "6", 20);
        _grafo.AgregarArista("4", "3", 2);
        _grafo.AgregarArista("4", "7", 2);
        _grafo.AgregarArista("5", "4", 6);
        _grafo.AgregarArista("5", "7", 10);
        _grafo.AgregarArista("7", "3", 10);
        _grafo.AgregarArista("7", "6", 5);
    }

    /// <summary>
    /// Actualiza combos, lista de aristas y matriz de costos.
    /// </summary>
    private void ActualizarInterfaz()
    {
        string[] nombres = _grafo.Nodos.Select(nodo => nodo.Nombre).ToArray();

        ActualizarCombo(_cmbOrigenArista, nombres);
        ActualizarCombo(_cmbDestinoArista, nombres);
        ActualizarCombo(_cmbOrigenDijkstra, nombres);
        ActualizarCombo(_cmbDestinoDijkstra, nombres);

        _lstAristas.Items.Clear();
        foreach (Arista arista in _grafo.Aristas)
        {
            _lstAristas.Items.Add(arista.ToString());
        }

        ActualizarMatriz();
        _panelGrafo.Invalidate();
    }

    /// <summary>
    /// Actualiza un ComboBox manteniendo seleccion automatic cuando hay datos.
    /// </summary>
    /// <param name="combo">ComboBox que se actualizara.</param>
    /// <param name="nombres">Nombres de los nodos disponibles.</param>
    private static void ActualizarCombo(ComboBox combo, string[] nombres)
    {
        string? seleccionado = combo.SelectedItem?.ToString();

        combo.Items.Clear();
        combo.Items.AddRange(nombres);

        if (seleccionado is not null && nombres.Contains(seleccionado))
        {
            combo.SelectedItem = seleccionado;
        }
        else if (combo.Items.Count > 0)
        {
            combo.SelectedIndex = 0;
        }
    }

    /// <summary>
    /// Dibuja la matriz de costos usando un DataGridView.
    /// </summary>
    private void ActualizarMatriz()
    {
        _tablaMatriz.Columns.Clear();
        _tablaMatriz.Rows.Clear();

        foreach (Nodo nodo in _grafo.Nodos)
        {
            _tablaMatriz.Columns.Add(nodo.Nombre, nodo.Nombre);
        }

        int[,] matriz = _grafo.ConstruirMatrizCostos();

        for (int fila = 0; fila < _grafo.Nodos.Count; fila++)
        {
            int indiceFila = _tablaMatriz.Rows.Add();
            _tablaMatriz.Rows[indiceFila].HeaderCell.Value = _grafo.Nodos[fila].Nombre;

            for (int columna = 0; columna < _grafo.Nodos.Count; columna++)
            {
                _tablaMatriz.Rows[indiceFila].Cells[columna].Value =
                    matriz[fila, columna] == Grafo.Infinito ? "INF" : matriz[fila, columna].ToString();
            }
        }
    }

    /// <summary>
    /// Dibuja una representacion grafica del grafo con nodos, flechas y pesos.
    /// </summary>
    /// <param name="sender">Panel que solicita el dibujo.</param>
    /// <param name="e">Datos graficos del evento Paint.</param>
    private void PanelGrafoPaint(object? sender, PaintEventArgs e)
    {
        Graphics grafico = e.Graphics;
        grafico.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
        grafico.Clear(_panelGrafo.BackColor);

        if (_grafo.Nodos.Count == 0)
        {
            DibujarTextoCentrado(grafico, "Agregue nodos para ver el grafo", _panelGrafo.ClientRectangle);
            return;
        }

        Dictionary<string, PointF> posiciones = CalcularPosicionesNodos();

        using Pen penArista = new(Color.FromArgb(68, 90, 111), 2);
        using SolidBrush brushPeso = new(Color.FromArgb(20, 35, 50));
        using Font fuentePeso = new("Segoe UI Semibold", 9F);

        penArista.CustomEndCap = new System.Drawing.Drawing2D.AdjustableArrowCap(5, 5);

        foreach (Arista arista in _grafo.Aristas)
        {
            PointF origen = posiciones[arista.Origen.Nombre];
            PointF destino = posiciones[arista.Destino.Nombre];
            bool existeAristaInversa = _grafo.Aristas.Any(otra =>
                otra.Origen.Nombre == arista.Destino.Nombre &&
                otra.Destino.Nombre == arista.Origen.Nombre);

            int desplazamiento = existeAristaInversa &&
    string.Compare(arista.Origen.Nombre, arista.Destino.Nombre, StringComparison.Ordinal) > 0
        ? -60
: existeAristaInversa ? 60 : 0;
            DibujarArista(grafico, penArista, brushPeso, fuentePeso, origen, destino, arista.Peso, desplazamiento);
        }

        foreach (Nodo nodo in _grafo.Nodos)
        {
            DibujarNodo(grafico, posiciones[nodo.Nombre], nodo.Nombre);
        }
    }

    /// <summary>
    /// Calcula posiciones circulares para distribuir los nodos dentro del panel.
    /// </summary>
    /// <returns>Diccionario con el nombre del nodo y su punto en pantalla.</returns>
    private Dictionary<string, PointF> CalcularPosicionesNodos()
    {
        Dictionary<string, PointF> posiciones = new();
        int cantidad = _grafo.Nodos.Count;
        float centroX = _panelGrafo.ClientSize.Width / 2F;
        float centroY = _panelGrafo.ClientSize.Height / 2F;
        float radio = Math.Max(45, Math.Min(_panelGrafo.ClientSize.Width, _panelGrafo.ClientSize.Height) / 2F - 45);

        if (EsGrafoGuiaNumerico())
        {
            posiciones["1"] = EscalarPunto(0.50F, 0.12F);
            posiciones["2"] = EscalarPunto(0.22F, 0.26F);
            posiciones["3"] = EscalarPunto(0.78F, 0.26F);
            posiciones["4"] = EscalarPunto(0.50F, 0.48F);
            posiciones["5"] = EscalarPunto(0.22F, 0.62F);
            posiciones["6"] = EscalarPunto(0.78F, 0.62F);
            posiciones["7"] = EscalarPunto(0.50F, 0.86F);
            return posiciones;
        }

        if (cantidad == 1)
        {
            posiciones[_grafo.Nodos[0].Nombre] = new PointF(centroX, centroY);
            return posiciones;
        }

        for (int indice = 0; indice < cantidad; indice++)
        {
            double angulo = -Math.PI / 2 + 2 * Math.PI * indice / cantidad;
            float x = centroX + radio * (float)Math.Cos(angulo);
            float y = centroY + radio * (float)Math.Sin(angulo);
            posiciones[_grafo.Nodos[indice].Nombre] = new PointF(x, y);
        }

        return posiciones;
    }

    /// <summary>
    /// Verifica si el grafo contiene los nodos 1 al 7 para usar el diseno de la guia.
    /// </summary>
    /// <returns>True si el grafo coincide con los nodos numericos del ejemplo.</returns>
    private bool EsGrafoGuiaNumerico()
    {
        string[] nombres = _grafo.Nodos.Select(nodo => nodo.Nombre).OrderBy(nombre => nombre).ToArray();
        return nombres.SequenceEqual(new[] { "1", "2", "3", "4", "5", "6", "7" });
    }

    /// <summary>
    /// Convierte coordenadas relativas del panel en coordenadas absolutas.
    /// </summary>
    /// <param name="porcentajeX">Posicion horizontal entre 0 y 1.</param>
    /// <param name="porcentajeY">Posicion vertical entre 0 y 1.</param>
    /// <returns>Punto escalado al tamano actual del panel.</returns>
    private PointF EscalarPunto(float porcentajeX, float porcentajeY)
    {
        return new PointF(
            _panelGrafo.ClientSize.Width * porcentajeX,
            _panelGrafo.ClientSize.Height * porcentajeY);
    }

    /// <summary>
    /// Dibuja una arista dirigida entre dos puntos, separando la flecha del borde del nodo.
    /// </summary>
    /// <param name="grafico">Superficie de dibujo.</param>
    /// <param name="penArista">Lapiz usado para la flecha.</param>
    /// <param name="brushPeso">Brocha usada para el peso.</param>
    /// <param name="fuentePeso">Fuente usada para el peso.</param>
    /// <param name="origen">Centro del nodo origen.</param>
    /// <param name="destino">Centro del nodo destino.</param>
    /// <param name="peso">Peso de la arista.</param>
    private static void DibujarArista(Graphics grafico, Pen penArista, Brush brushPeso, Font fuentePeso, PointF origen, PointF destino, int peso, int desplazamiento)
    {
        const float radioNodo = 24F;
        float dx = destino.X - origen.X;
        float dy = destino.Y - origen.Y;
        float longitud = Math.Max(1F, (float)Math.Sqrt(dx * dx + dy * dy));
        float ux = dx / longitud;
        float uy = dy / longitud;
        float perpendicularX = -uy;
        float perpendicularY = ux;

        PointF inicio = new(
            origen.X + ux * radioNodo + perpendicularX * desplazamiento,
            origen.Y + uy * radioNodo + perpendicularY * desplazamiento);
        PointF fin = new(
            destino.X - ux * radioNodo + perpendicularX * desplazamiento,
            destino.Y - uy * radioNodo + perpendicularY * desplazamiento);

        grafico.DrawLine(penArista, inicio, fin);

        int direccionSeparacion = desplazamiento == 0 ? 0 : Math.Sign(desplazamiento);
        PointF puntoMedio = new(
            (inicio.X + fin.X) / 2F + perpendicularX * direccionSeparacion * 25,
(inicio.Y + fin.Y) / 2F + perpendicularY * direccionSeparacion * 25);

        SizeF tamanoPeso = grafico.MeasureString(peso.ToString(), fuentePeso);
        RectangleF fondoPeso = new(
            puntoMedio.X - tamanoPeso.Width / 2F - 5,
            puntoMedio.Y - tamanoPeso.Height / 2F - 3,
            tamanoPeso.Width + 10,
            tamanoPeso.Height + 6);

        using SolidBrush brushFondo = new(Color.FromArgb(250, 252, 255));
        grafico.FillRectangle(brushFondo, fondoPeso);
        grafico.DrawString(peso.ToString(), fuentePeso, brushPeso, puntoMedio.X - tamanoPeso.Width / 2F, puntoMedio.Y - tamanoPeso.Height / 2F);
    }

    /// <summary>
    /// Dibuja un nodo como circulo con su nombre centrado.
    /// </summary>
    /// <param name="grafico">Superficie de dibujo.</param>
    /// <param name="centro">Centro del nodo.</param>
    /// <param name="nombre">Nombre que se mostrara.</param>
    private static void DibujarNodo(Graphics grafico, PointF centro, string nombre)
    {
        const float diametro = 48F;
        RectangleF circulo = new(centro.X - diametro / 2F, centro.Y - diametro / 2F, diametro, diametro);

        using SolidBrush brushNodo = new(Color.FromArgb(0, 120, 212));
        using Pen penBorde = new(Color.FromArgb(5, 74, 130), 2);
        using SolidBrush brushTexto = new(Color.White);
        using Font fuenteNodo = new("Segoe UI Semibold", 11F);

        grafico.FillEllipse(brushNodo, circulo);
        grafico.DrawEllipse(penBorde, circulo);

        SizeF tamanoTexto = grafico.MeasureString(nombre, fuenteNodo);
        grafico.DrawString(nombre, fuenteNodo, brushTexto, centro.X - tamanoTexto.Width / 2F, centro.Y - tamanoTexto.Height / 2F);
    }

    /// <summary>
    /// Dibuja un texto centrado dentro de un rectangulo.
    /// </summary>
    /// <param name="grafico">Superficie de dibujo.</param>
    /// <param name="texto">Texto a mostrar.</param>
    /// <param name="rectangulo">Area disponible.</param>
    private static void DibujarTextoCentrado(Graphics grafico, string texto, Rectangle rectangulo)
    {
        using Font fuente = new("Segoe UI", 11F);
        using SolidBrush brush = new(Color.FromArgb(90, 100, 110));
        SizeF tamano = grafico.MeasureString(texto, fuente);
        grafico.DrawString(texto, fuente, brush, rectangulo.Left + (rectangulo.Width - tamano.Width) / 2F, rectangulo.Top + (rectangulo.Height - tamano.Height) / 2F);
    }

    /// <summary>
    /// Muestra un mensaje de advertencia en una ventana emergente.
    /// </summary>
    /// <param name="mensaje">Texto que se mostrara al usuario.</param>
    private static void MostrarAdvertencia(string mensaje)
    {
        MessageBox.Show(mensaje, "Validacion", MessageBoxButtons.OK, MessageBoxIcon.Warning);
    }

    /// <summary>
    /// Crea un panel blanco con borde suave para una seccion principal.
    /// </summary>
    private static Panel CrearPanelSeccion()
    {
        return new Panel
        {
            BackColor = Color.White,
            Margin = new Padding(8),
            Padding = new Padding(8)
        };
    }

    /// <summary>
    /// Crea un titulo principal.
    /// </summary>
    private static Label CrearTitulo(string texto)
    {
        return new Label
        {
            Text = texto,
            AutoSize = true,
            Font = new Font("Segoe UI Semibold", 16F),
            ForeColor = Color.FromArgb(28, 42, 58)
        };
    }

    /// <summary>
    /// Crea un subtitulo para agrupar controles.
    /// </summary>
    private static Label CrearSubtitulo(string texto)
    {
        return new Label
        {
            Text = texto,
            AutoSize = true,
            Font = new Font("Segoe UI Semibold", 12F),
            ForeColor = Color.FromArgb(28, 42, 58)
        };
    }

    /// <summary>
    /// Crea una etiqueta para entradas de datos.
    /// </summary>
    private static Label CrearEtiqueta(string texto)
    {
        return new Label
        {
            Text = texto,
            AutoSize = true,
            ForeColor = Color.FromArgb(70, 82, 96)
        };
    }

    /// <summary>
    /// Crea un boton principal.
    /// </summary>
    private static Button CrearBoton(string texto)
    {
        return new Button
        {
            Text = texto,
            Width = 100,
            Height = 32,
            BackColor = Color.FromArgb(0, 120, 212),
            ForeColor = Color.White,
            FlatStyle = FlatStyle.Flat
        };
    }

    /// <summary>
    /// Crea un boton secundario.
    /// </summary>
    private static Button CrearBotonSecundario(string texto)
    {
        return new Button
        {
            Text = texto,
            Width = 100,
            Height = 32,
            BackColor = Color.FromArgb(232, 236, 240),
            ForeColor = Color.FromArgb(28, 42, 58),
            FlatStyle = FlatStyle.Flat
        };
    }
}
