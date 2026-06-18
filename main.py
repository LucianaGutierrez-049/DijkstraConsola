import heapq
import math
import random
import time
import tkinter as tk
from tkinter import messagebox, scrolledtext, simpledialog, ttk


class Nodo:
    """Representa un nodo del grafo."""

    def __init__(self, identificador, x, y):
        self.identificador = identificador
        self.x = x
        self.y = y


class Arista:
    """Representa una arista dirigida y ponderada."""

    def __init__(self, origen, destino, peso):
        self.origen = origen
        self.destino = destino
        self.peso = peso


class Grafo:
    """Administra nodos, aristas y los algoritmos de rutas mas cortas."""

    def __init__(self):
        self.nodos = {}
        self.aristas = []

    def limpiar(self):
        """Elimina todos los elementos del grafo."""
        self.nodos.clear()
        self.aristas.clear()

    def agregar_nodo(self, x, y):
        """Agrega un nodo numerado automaticamente."""
        identificador = len(self.nodos) + 1
        nodo = Nodo(identificador, x, y)
        self.nodos[identificador] = nodo
        return nodo

    def agregar_arista(self, origen_id, destino_id, peso):
        """Agrega o reemplaza una arista dirigida con peso positivo."""
        if origen_id == destino_id or peso <= 0:
            return None

        origen = self.nodos.get(origen_id)
        destino = self.nodos.get(destino_id)

        if origen is None or destino is None:
            return None

        self.aristas = [
            arista
            for arista in self.aristas
            if not (
                arista.origen.identificador == origen_id
                and arista.destino.identificador == destino_id
            )
        ]

        arista = Arista(origen, destino, peso)
        self.aristas.append(arista)
        return arista

    def obtener_peso_arista(self, origen_id, destino_id):
        """Obtiene el peso de una arista directa si existe."""
        for arista in self.aristas:
            if (
                arista.origen.identificador == origen_id
                and arista.destino.identificador == destino_id
            ):
                return arista.peso

        return None

    def pesos_de_camino(self, camino):
        """Devuelve los pesos de cada arista que forma un camino."""
        pesos = []

        for indice in range(len(camino) - 1):
            peso = self.obtener_peso_arista(camino[indice], camino[indice + 1])

            if peso is None:
                return []

            pesos.append(peso)

        return pesos

    def adyacencias(self):
        """Construye una lista de adyacencia para Dijkstra."""
        resultado = {nodo_id: [] for nodo_id in self.nodos}

        for arista in self.aristas:
            resultado[arista.origen.identificador].append(
                (arista.destino.identificador, arista.peso)
            )

        return resultado

    def dijkstra(self, origen_id):
        """Calcula distancias minimas desde un nodo origen."""
        if origen_id not in self.nodos:
            raise ValueError("El nodo origen no existe.")

        adyacencias = self.adyacencias()
        distancias = {nodo_id: math.inf for nodo_id in self.nodos}
        predecesores = {nodo_id: None for nodo_id in self.nodos}
        distancias[origen_id] = 0

        cola = [(0, origen_id)]

        while cola:
            distancia_actual, nodo_actual = heapq.heappop(cola)

            if distancia_actual > distancias[nodo_actual]:
                continue

            for vecino, peso in adyacencias[nodo_actual]:
                nueva_distancia = distancia_actual + peso

                if nueva_distancia < distancias[vecino]:
                    distancias[vecino] = nueva_distancia
                    predecesores[vecino] = nodo_actual
                    heapq.heappush(cola, (nueva_distancia, vecino))

        return distancias, predecesores

    def reconstruir_camino(self, origen_id, destino_id, predecesores):
        """Reconstruye el camino desde el origen hasta un destino."""
        camino = []
        actual = destino_id

        while actual is not None:
            camino.insert(0, actual)
            actual = predecesores[actual]

        if not camino or camino[0] != origen_id:
            return []

        return camino

    def floyd_warshall(self, origen_id):
        """Calcula caminos minimos desde un origen usando Floyd-Warshall."""
        if origen_id not in self.nodos:
            raise ValueError("El nodo origen no existe.")

        distancias, siguientes = self.floyd_warshall_completo()
        nodos_ids = sorted(self.nodos)
        caminos = {
            destino_id: self.reconstruir_camino_floyd(origen_id, destino_id, siguientes)
            for destino_id in nodos_ids
        }
        distancias_origen = {
            destino_id: distancias[origen_id][destino_id]
            for destino_id in nodos_ids
        }

        return distancias_origen, caminos

    def floyd_warshall_completo(self):
        """Calcula la matriz completa de caminos minimos entre todos los pares."""
        nodos_ids = sorted(self.nodos)
        distancias = {
            i: {j: math.inf for j in nodos_ids}
            for i in nodos_ids
        }
        siguientes = {
            i: {j: None for j in nodos_ids}
            for i in nodos_ids
        }

        for nodo_id in nodos_ids:
            distancias[nodo_id][nodo_id] = 0
            siguientes[nodo_id][nodo_id] = nodo_id

        for arista in self.aristas:
            origen = arista.origen.identificador
            destino = arista.destino.identificador

            if arista.peso < distancias[origen][destino]:
                distancias[origen][destino] = arista.peso
                siguientes[origen][destino] = destino

        for intermedio in nodos_ids:
            for origen in nodos_ids:
                for destino in nodos_ids:
                    nueva_distancia = (
                        distancias[origen][intermedio]
                        + distancias[intermedio][destino]
                    )

                    if nueva_distancia < distancias[origen][destino]:
                        distancias[origen][destino] = nueva_distancia
                        siguientes[origen][destino] = siguientes[origen][intermedio]

        return distancias, siguientes

    def reconstruir_camino_floyd(self, origen_id, destino_id, siguientes):
        """Reconstruye una ruta usando la matriz de siguientes de Floyd-Warshall."""
        if siguientes[origen_id][destino_id] is None:
            return []

        camino = [origen_id]
        actual = origen_id

        while actual != destino_id:
            actual = siguientes[actual][destino_id]

            if actual is None:
                return []

            camino.append(actual)

        return camino


class SimuladorGrafos:
    """Interfaz grafica para construir grafos y ejecutar rutas mas cortas."""

    RADIO_NODO = 22
    COLOR_NODO = "#1976d2"
    COLOR_NODO_SELECCIONADO = "#f57c00"
    COLOR_ARISTA = "#455a64"
    COLOR_RUTA = "#d32f2f"

    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Grafos - Rutas mas cortas")
        self.root.geometry("1120x720")
        self.root.minsize(1000, 650)

        self.grafo = Grafo()
        self.modo = tk.StringVar(value="nodo")
        self.nodo_arista_origen = None
        self.nodo_arrastrado = None
        self.ultimo_origen = None
        self.ultimos_caminos = {}
        self.ultimas_distancias = {}
        self.resultados_por_fila = {}
        self.texto_resultado = tk.StringVar(value="")
        self.texto_resumen_ruta = tk.StringVar(value="")
        self.texto_respuesta = tk.StringVar(value="")

        self.nodo_inicial = tk.StringVar()
        self.metodo = tk.StringVar(value="Dijkstra")
        self.cantidad_nodos = tk.IntVar(value=7)
        self.cantidad_aristas = tk.IntVar(value=10)
        self.crear_interfaz()
        self.actualizar_combos_nodos()

    def crear_interfaz(self):
        """Crea todos los controles de la ventana."""
        self.configurar_estilos()

        contenedor = ttk.Frame(self.root, padding=10)
        contenedor.pack(fill=tk.BOTH, expand=True)

        barra = ttk.Frame(contenedor)
        barra.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(
            barra,
            text="Modo agregar nodo",
            command=lambda: self.cambiar_modo("nodo"),
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Modo agregar arista",
            command=lambda: self.cambiar_modo("arista"),
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Label(barra, text="Nodo inicial:").pack(side=tk.LEFT, padx=(18, 6))

        self.combo_origen = ttk.Combobox(
            barra,
            textvariable=self.nodo_inicial,
            width=8,
            state="readonly",
        )
        self.combo_origen.bind("<<ComboboxSelected>>", self.cambiar_nodo_inicial)
        self.combo_origen.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Label(barra, text="Metodo:").pack(side=tk.LEFT, padx=(10, 6))

        self.combo_metodo = ttk.Combobox(
            barra,
            textvariable=self.metodo,
            values=("Dijkstra", "Floyd-Warshall"),
            width=15,
            state="readonly",
        )
        self.combo_metodo.bind("<<ComboboxSelected>>", self.cambiar_metodo)
        self.combo_metodo.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Calcular caminos mas cortos",
            command=self.calcular_rutas,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Reiniciar resultados",
            command=self.reiniciar_resultados,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Comparar Dijkstra vs Floyd-Warshall",
            command=self.comparar_metodos,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Ver matriz Floyd-Warshall",
            command=self.ver_matriz_floyd,
        ).pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(
            barra,
            text="Limpiar grafo",
            command=self.limpiar_grafo,
        ).pack(side=tk.LEFT, padx=(0, 8))

        self.lbl_modo = ttk.Label(barra, text="Modo actual: agregar nodo")
        self.lbl_modo.pack(side=tk.RIGHT)

        barra_generador = ttk.Frame(contenedor)
        barra_generador.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(barra_generador, text="Generar grafo:").pack(side=tk.LEFT, padx=(0, 8))
        ttk.Label(barra_generador, text="Nodos").pack(side=tk.LEFT)
        ttk.Spinbox(
            barra_generador,
            from_=1,
            to=30,
            width=5,
            textvariable=self.cantidad_nodos,
        ).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(barra_generador, text="Aristas").pack(side=tk.LEFT)
        ttk.Spinbox(
            barra_generador,
            from_=0,
            to=200,
            width=5,
            textvariable=self.cantidad_aristas,
        ).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Button(
            barra_generador,
            text="Generar grafo aleatorio",
            command=self.generar_grafo_aleatorio,
        ).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Label(
            barra_generador,
            text="Tambien puedes agregar nodos y aristas manualmente en el Canvas.",
        ).pack(side=tk.LEFT, padx=(8, 0))

        cuerpo = ttk.PanedWindow(contenedor, orient=tk.HORIZONTAL)
        cuerpo.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            cuerpo,
            bg="#fbfcfe",
            highlightthickness=1,
            highlightbackground="#cfd8dc",
        )
        self.canvas.bind("<Button-1>", self.canvas_click)
        self.canvas.bind("<B1-Motion>", self.canvas_arrastrar)
        self.canvas.bind("<ButtonRelease-1>", self.canvas_soltar)
        cuerpo.add(self.canvas, weight=3)

        panel_resultados = ttk.Frame(cuerpo, padding=(10, 0, 0, 0))
        cuerpo.add(panel_resultados, weight=1)

        ttk.Label(
            panel_resultados,
            textvariable=self.texto_resultado,
            font=("Segoe UI", 12, "bold"),
            wraplength=420,
        ).pack(anchor=tk.W, pady=(0, 8))

        columnas = ("origen", "destino", "distancia", "camino", "suma", "tiempo", "funcionamiento")
        marco_tabla = ttk.Frame(panel_resultados)
        marco_tabla.pack(fill=tk.BOTH, expand=True)

        self.tabla = ttk.Treeview(
            marco_tabla,
            columns=columnas,
            show="headings",
            height=10,
        )
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar_resultado)

        scroll_tabla_y = ttk.Scrollbar(marco_tabla, orient=tk.VERTICAL, command=self.tabla.yview)
        scroll_tabla_x = ttk.Scrollbar(marco_tabla, orient=tk.HORIZONTAL, command=self.tabla.xview)
        self.tabla.configure(
            yscrollcommand=scroll_tabla_y.set,
            xscrollcommand=scroll_tabla_x.set,
        )
        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_tabla_y.grid(row=0, column=1, sticky="ns")
        scroll_tabla_x.grid(row=1, column=0, sticky="ew")
        marco_tabla.columnconfigure(0, weight=1)
        marco_tabla.rowconfigure(0, weight=1)
        self.configurar_tabla_resultados()

        tarjeta_resultado = tk.Frame(
            panel_resultados,
            bg="#eef7ff",
            highlightbackground="#90caf9",
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        tarjeta_resultado.pack(fill=tk.X, pady=(10, 0))

        tk.Label(
            tarjeta_resultado,
            text="Respuesta",
            bg="#eef7ff",
            fg="#0d47a1",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor=tk.W)

        tk.Label(
            tarjeta_resultado,
            textvariable=self.texto_resumen_ruta,
            bg="#eef7ff",
            fg="#1b5e20",
            font=("Segoe UI", 10, "bold"),
            wraplength=420,
            justify=tk.LEFT,
        ).pack(anchor=tk.W, pady=(6, 0))

        tk.Label(
            tarjeta_resultado,
            textvariable=self.texto_respuesta,
            bg="#eef7ff",
            fg="#b71c1c",
            font=("Segoe UI", 10),
            wraplength=420,
            justify=tk.LEFT,
        ).pack(anchor=tk.W, pady=(6, 0))

        tarjeta_diferencia = tk.Frame(
            panel_resultados,
            bg="#f3e5f5",
            highlightbackground="#ce93d8",
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        tarjeta_diferencia.pack(fill=tk.X, pady=(10, 0))

        tk.Label(
            tarjeta_diferencia,
            text="Diferencia entre Dijkstra y Floyd-Warshall",
            bg="#f3e5f5",
            fg="#4a148c",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor=tk.W)

        self.txt_diferencia_metodos = scrolledtext.ScrolledText(
            tarjeta_diferencia,
            height=7,
            wrap=tk.WORD,
            bg="#f3e5f5",
            fg="#4a148c",
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            borderwidth=0,
        )
        self.txt_diferencia_metodos.pack(fill=tk.X, pady=(6, 0))
        self.txt_diferencia_metodos.insert(
            tk.END,
            "Dijkstra:\n"
            "- Calcula caminos minimos desde un solo nodo inicial.\n"
            "- En cada paso selecciona el nodo no visitado con menor distancia acumulada.\n"
            "- Actualiza distancias y guarda predecesores para reconstruir rutas.\n\n"
            "Floyd-Warshall:\n"
            "- Calcula internamente una matriz de distancias entre todos los pares de nodos.\n"
            "- Compara si conviene ir directo o pasar por nodos intermedios.\n"
            "- En esta interfaz se muestran solo las rutas que parten del nodo inicial.\n\n"
            "Por eso ambos pueden dar la misma ruta desde un mismo inicio, pero el procedimiento interno es diferente.",
        )
        self.txt_diferencia_metodos.configure(state=tk.DISABLED)

        tarjeta_detalle = tk.Frame(
            panel_resultados,
            bg="#fff8e1",
            highlightbackground="#ffcc80",
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        tarjeta_detalle.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        tk.Label(
            tarjeta_detalle,
            text="Funcionamiento de la ruta seleccionada",
            bg="#fff8e1",
            fg="#e65100",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor=tk.W)

        self.txt_detalle_funcionamiento = scrolledtext.ScrolledText(
            tarjeta_detalle,
            height=13,
            wrap=tk.WORD,
            bg="#ffffff",
            relief=tk.FLAT,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        self.txt_detalle_funcionamiento.pack(fill=tk.BOTH, expand=True, pady=(8, 0))
        self.txt_detalle_funcionamiento.insert(
            tk.END,
            "Calcula los caminos mas cortos y selecciona una fila para ver aqui la explicacion completa.",
        )
        self.txt_detalle_funcionamiento.configure(state=tk.DISABLED)

        self.txt_instrucciones = tk.Text(
            panel_resultados,
            height=6,
            wrap=tk.WORD,
            bg="#ffffff",
            relief=tk.SOLID,
            borderwidth=1,
        )
        self.txt_instrucciones.pack(fill=tk.X, pady=(10, 0))
        self.txt_instrucciones.insert(
            tk.END,
            "Uso:\n"
            "1. Modo agregar nodo: haga clic en el Canvas.\n"
            "2. Para mover un nodo, arrastrelo con el mouse.\n"
            "3. Modo agregar arista: seleccione origen y destino.\n"
            "4. Ingrese un peso positivo cuando se solicite.\n"
            "5. Elija nodo inicial, metodo y calcule.\n"
            "6. La tabla explica cada camino minimo encontrado.\n\n"
            "Como explicar la interfaz:\n"
            "- El Canvas es el area donde se arma libremente el grafo.\n"
            "- Los nodos son circulos numerados y las flechas representan aristas dirigidas.\n"
            "- El peso de cada flecha es el costo usado por los algoritmos.\n"
            "- El panel de resultados muestra distancia, ruta, suma de pesos y explicacion.\n"
            "- Las aristas resaltadas muestran los caminos minimos calculados.",
        )
        self.txt_instrucciones.configure(state=tk.DISABLED)

    def configurar_estilos(self):
        """Aplica estilos visuales a la tabla de resultados."""
        estilo = ttk.Style()
        estilo.configure("Treeview", rowheight=34, font=("Segoe UI", 9))
        estilo.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))

    def cambiar_metodo(self, _evento=None):
        """Actualiza la tabla cuando el usuario cambia de algoritmo."""
        self.limpiar_resultados()
        self.configurar_tabla_resultados()
        self.redibujar()

        if self.grafo.nodos:
            self.calcular_rutas()

    def cambiar_nodo_inicial(self, _evento=None):
        """Limpia resultados cuando cambia el nodo inicial."""
        self.limpiar_resultados()
        self.redibujar()

    def configurar_tabla_resultados(self):
        """Configura la tabla para mostrar caminos desde el nodo inicial."""
        self.tabla.delete(*self.tabla.get_children())
        self.texto_resultado.set("Resultado de la ruta mas corta")
        columnas = ("origen", "destino", "distancia", "camino", "suma", "tiempo", "funcionamiento")
        self.tabla.configure(columns=columnas)
        self.tabla.heading("origen", text="Nodo origen")
        self.tabla.heading("destino", text="Nodo destino")
        self.tabla.heading("distancia", text="Distancia minima")
        self.tabla.heading("camino", text="Ruta mas corta")
        self.tabla.heading("suma", text="Suma de pesos")
        self.tabla.heading("tiempo", text="Tiempo ejecucion")
        self.tabla.heading("funcionamiento", text="Funcionamiento del camino corto")
        self.tabla.column("origen", width=80, anchor=tk.CENTER)
        self.tabla.column("destino", width=80, anchor=tk.CENTER)
        self.tabla.column("distancia", width=105, anchor=tk.CENTER)
        self.tabla.column("camino", width=180, anchor=tk.W)
        self.tabla.column("suma", width=120, anchor=tk.CENTER)
        self.tabla.column("tiempo", width=115, anchor=tk.CENTER)
        self.tabla.column("funcionamiento", width=360, anchor=tk.W)

    def cambiar_modo(self, modo):
        """Cambia entre creacion de nodos y aristas."""
        self.modo.set(modo)
        self.nodo_arista_origen = None

        texto = "agregar nodo" if modo == "nodo" else "agregar arista"
        self.lbl_modo.configure(text=f"Modo actual: {texto}")
        self.redibujar()

    def canvas_click(self, evento):
        """Atiende los clics del usuario dentro del Canvas."""
        nodo = self.obtener_nodo_en_posicion(evento.x, evento.y)

        if nodo is not None and self.modo.get() == "nodo":
            self.nodo_arrastrado = nodo
            return

        if self.modo.get() == "nodo":
            self.agregar_nodo(evento.x, evento.y)
        else:
            self.seleccionar_nodo_para_arista(evento.x, evento.y)

    def canvas_arrastrar(self, evento):
        """Desplaza un nodo y actualiza automaticamente sus aristas."""
        if self.nodo_arrastrado is None:
            return

        margen = self.RADIO_NODO + 4
        ancho = max(margen, self.canvas.winfo_width() - margen)
        alto = max(margen, self.canvas.winfo_height() - margen)
        self.nodo_arrastrado.x = min(max(evento.x, margen), ancho)
        self.nodo_arrastrado.y = min(max(evento.y, margen), alto)
        self.limpiar_resultados()
        self.redibujar()

    def canvas_soltar(self, _evento):
        """Termina el arrastre de un nodo."""
        self.nodo_arrastrado = None

    def generar_grafo_aleatorio(self):
        """Genera un grafo dirigido aleatorio con la cantidad indicada."""
        cantidad_nodos = int(self.cantidad_nodos.get())
        cantidad_aristas = int(self.cantidad_aristas.get())
        max_aristas = cantidad_nodos * (cantidad_nodos - 1)

        if cantidad_nodos < 1:
            messagebox.showwarning("Validacion", "La cantidad de nodos debe ser mayor que cero.")
            return

        if cantidad_aristas < 0:
            messagebox.showwarning("Validacion", "La cantidad de aristas no puede ser negativa.")
            return

        if cantidad_aristas > max_aristas:
            messagebox.showwarning(
                "Validacion",
                f"Con {cantidad_nodos} nodos solo se pueden crear hasta {max_aristas} aristas dirigidas sin repetir.",
            )
            return

        self.grafo.limpiar()
        self.nodo_arista_origen = None
        self.limpiar_resultados()

        ancho = max(600, self.canvas.winfo_width())
        alto = max(420, self.canvas.winfo_height())
        centro_x = ancho / 2
        centro_y = alto / 2
        radio = max(80, min(ancho, alto) / 2 - 70)

        for indice in range(cantidad_nodos):
            angulo = -math.pi / 2 + 2 * math.pi * indice / cantidad_nodos
            x = int(centro_x + radio * math.cos(angulo))
            y = int(centro_y + radio * math.sin(angulo))
            self.grafo.agregar_nodo(x, y)

        posibles_aristas = [
            (origen, destino)
            for origen in self.grafo.nodos
            for destino in self.grafo.nodos
            if origen != destino
        ]
        random.shuffle(posibles_aristas)

        for origen, destino in posibles_aristas[:cantidad_aristas]:
            self.grafo.agregar_arista(origen, destino, random.randint(1, 20))

        self.actualizar_combos_nodos()
        self.redibujar()

    def agregar_nodo(self, x, y):
        """Agrega un nodo numerado en la posicion indicada."""
        if not self.posicion_libre(x, y):
            messagebox.showwarning(
                "Validacion",
                "El nodo esta demasiado cerca de otro. Elija otra posicion.",
            )
            return

        self.grafo.agregar_nodo(x, y)
        self.actualizar_combos_nodos()
        self.limpiar_resultados()
        self.redibujar()

    def seleccionar_nodo_para_arista(self, x, y):
        """Selecciona dos nodos y solicita el peso de la arista."""
        nodo = self.obtener_nodo_en_posicion(x, y)

        if nodo is None:
            return

        if self.nodo_arista_origen is None:
            self.nodo_arista_origen = nodo
            self.redibujar()
            return

        if nodo.identificador == self.nodo_arista_origen.identificador:
            messagebox.showwarning("Validacion", "Seleccione dos nodos distintos.")
            return

        peso = simpledialog.askfloat(
            "Peso de la arista",
            f"Peso de {self.nodo_arista_origen.identificador} -> {nodo.identificador}:",
            minvalue=0.000001,
            parent=self.root,
        )

        if peso is None:
            self.nodo_arista_origen = None
            self.redibujar()
            return

        self.grafo.agregar_arista(
            self.nodo_arista_origen.identificador,
            nodo.identificador,
            peso,
        )

        self.nodo_arista_origen = None
        self.limpiar_resultados()
        self.redibujar()

    def calcular_rutas(self):
        """Calcula caminos minimos desde el origen hacia todos los destinos."""
        if not self.nodo_inicial.get():
            messagebox.showwarning("Validacion", "Seleccione el nodo inicial.")
            return

        origen_id = int(self.nodo_inicial.get())
        metodo = self.metodo.get()

        inicio_tiempo = time.perf_counter()

        if metodo == "Floyd-Warshall":
            distancias, caminos = self.grafo.floyd_warshall(origen_id)
        else:
            distancias, predecesores = self.grafo.dijkstra(origen_id)
            caminos = {
                destino_id: self.grafo.reconstruir_camino(
                    origen_id,
                    destino_id,
                    predecesores,
                )
                for destino_id in self.grafo.nodos
            }

        tiempo_ms = (time.perf_counter() - inicio_tiempo) * 1000
        resultados = []

        for destino_id in sorted(self.grafo.nodos):
            distancia = distancias[destino_id]
            camino = caminos[destino_id]
            suma_pesos = self.obtener_texto_suma_pesos(camino, distancia)
            resultados.append(
                {
                    "metodo": metodo,
                    "origen": origen_id,
                    "destino": destino_id,
                    "distancia": distancia,
                    "camino": camino,
                    "suma": suma_pesos,
                    "tiempo": tiempo_ms,
                    "funcionamiento": self.explicar_camino(
                        metodo,
                        origen_id,
                        destino_id,
                        distancia,
                        camino,
                    ),
                }
            )

        self.mostrar_resultados(resultados)
        self.texto_resultado.set(
            f"Nodo inicial: {origen_id} | Metodo: {metodo}"
        )
        alcanzables = sum(
            1
            for resultado in resultados
            if resultado["destino"] != origen_id
            and resultado["camino"]
            and not math.isinf(resultado["distancia"])
        )
        self.texto_respuesta.set(
            f"Se calcularon los caminos mas cortos desde el nodo inicial {origen_id} "
            f"hacia todos los nodos alcanzables. Rutas alcanzables: {alcanzables}."
        )

    def mostrar_resultados(self, resultados):
        """Muestra todos los caminos calculados y resalta sus aristas."""
        self.configurar_tabla_resultados()
        self.resultados_por_fila.clear()
        self.ultimo_origen = resultados[0]["origen"]
        self.ultimos_caminos = {}
        self.ultimas_distancias = {}
        self.texto_resultado.set("Ruta mas corta seleccionada")

        for indice, resultado in enumerate(resultados, start=1):
            item_id = f"resultado-{indice}"
            texto_distancia = (
                "INF"
                if math.isinf(resultado["distancia"])
                else self.formatear_peso(resultado["distancia"])
            )
            texto_camino = (
                "No existe ruta"
                if not resultado["camino"]
                else " \u2192 ".join(map(str, resultado["camino"]))
            )
            self.resultados_por_fila[item_id] = resultado
            self.tabla.insert(
                "",
                tk.END,
                iid=item_id,
                values=(
                    resultado["origen"],
                    resultado["destino"],
                    texto_distancia,
                    texto_camino,
                    resultado["suma"],
                    self.formatear_tiempo(resultado["tiempo"]),
                    resultado["funcionamiento"],
                ),
            )

        self.mostrar_resumen_camino_mas_corto(resultados)
        self.mostrar_detalle_general(resultados)
        caminos = {
            resultado["destino"]: resultado["camino"]
            for resultado in resultados
        }
        self.resaltar_arbol_caminos(caminos)

    def obtener_texto_suma_pesos(self, camino, distancia):
        """Devuelve la suma de pesos en formato legible."""
        if not camino or math.isinf(distancia):
            return "No existe ruta"

        if len(camino) == 1:
            return "0"

        pesos = self.grafo.pesos_de_camino(camino)
        suma_pesos = " + ".join(self.formatear_peso(peso) for peso in pesos)
        return f"{suma_pesos} = {self.formatear_peso(sum(pesos))}"

    def obtener_mejor_resultado(self, resultados):
        """Devuelve la ruta mas corta alcanzable desde el origen."""
        candidatos = [
            resultado
            for resultado in resultados
            if resultado["destino"] != resultado["origen"]
            and resultado["camino"]
            and not math.isinf(resultado["distancia"])
        ]

        if not candidatos:
            return None

        return min(candidatos, key=lambda resultado: resultado["distancia"])

    def obtener_item_resultado(self, resultado_buscado):
        """Obtiene el id de tabla asociado a un resultado."""
        for item_id, resultado in self.resultados_por_fila.items():
            if resultado is resultado_buscado:
                return item_id

        return None

    def comparar_metodos(self):
        """Compara resultados desde el nodo inicial usando ambos algoritmos."""
        if not self.nodo_inicial.get():
            messagebox.showwarning("Validacion", "Seleccione el nodo inicial.")
            return

        origen_id = int(self.nodo_inicial.get())
        resultados = []

        for metodo in ("Dijkstra", "Floyd-Warshall"):
            inicio_tiempo = time.perf_counter()

            if metodo == "Floyd-Warshall":
                distancias, caminos = self.grafo.floyd_warshall(origen_id)
            else:
                distancias, predecesores = self.grafo.dijkstra(origen_id)
                caminos = {
                    destino_id: self.grafo.reconstruir_camino(
                        origen_id,
                        destino_id,
                        predecesores,
                    )
                    for destino_id in self.grafo.nodos
                }

            tiempo_ms = (time.perf_counter() - inicio_tiempo) * 1000

            for destino_id in sorted(self.grafo.nodos):
                distancia = distancias[destino_id]
                camino = caminos[destino_id]
                explicacion = self.explicar_camino(
                    metodo,
                    origen_id,
                    destino_id,
                    distancia,
                    camino,
                )
                resultados.append(
                    {
                        "metodo": metodo,
                        "origen": origen_id,
                        "destino": destino_id,
                        "distancia": distancia,
                        "camino": camino,
                        "suma": self.obtener_texto_suma_pesos(camino, distancia),
                        "tiempo": tiempo_ms,
                        "funcionamiento": f"{metodo}: {explicacion}",
                    }
                )

        self.mostrar_resultados(resultados)
        self.texto_resultado.set(f"Comparacion desde nodo inicial {origen_id}")
        self.texto_respuesta.set(
            "Se compararon Dijkstra y Floyd-Warshall desde el mismo nodo inicial. "
            "Pueden dar las mismas distancias, aunque calculan de forma diferente."
        )

    def ver_matriz_floyd(self):
        """Muestra la matriz completa de Floyd-Warshall en una ventana."""
        if not self.grafo.nodos:
            messagebox.showwarning("Validacion", "Agregue nodos antes de ver la matriz.")
            return

        distancias, _siguientes = self.grafo.floyd_warshall_completo()
        nodos_ids = sorted(self.grafo.nodos)
        ventana = tk.Toplevel(self.root)
        ventana.title("Matriz Floyd-Warshall")
        ventana.geometry("620x420")

        texto = scrolledtext.ScrolledText(
            ventana,
            wrap=tk.NONE,
            font=("Consolas", 10),
        )
        texto.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        encabezado = "Origen\\Destino".ljust(15) + "".join(str(nodo).rjust(8) for nodo in nodos_ids)
        texto.insert(tk.END, encabezado + "\n")
        texto.insert(tk.END, "-" * len(encabezado) + "\n")

        for origen in nodos_ids:
            fila = str(origen).ljust(15)

            for destino in nodos_ids:
                valor = distancias[origen][destino]
                fila += ("INF" if math.isinf(valor) else self.formatear_peso(valor)).rjust(8)

            texto.insert(tk.END, fila + "\n")

        texto.configure(state=tk.DISABLED)

    def reiniciar_resultados(self):
        """Limpia solo resultados y resaltado, conservando el grafo."""
        self.limpiar_resultados()
        self.configurar_tabla_resultados()
        self.redibujar()

    def mostrar_resumen_camino_mas_corto(self, resultados):
        """Muestra la ruta mas corta entre todos los destinos alcanzables."""
        candidatos = [
            resultado
            for resultado in resultados
            if resultado["destino"] != resultado["origen"]
            and not math.isinf(resultado["distancia"])
            and resultado["camino"]
        ]

        if not candidatos:
            origen_id = resultados[0]["origen"]
            self.texto_resumen_ruta.set(
                f"Ruta mas corta general: no existe ruta desde el nodo {origen_id} hacia otros nodos."
            )
            return

        mejor = min(candidatos, key=lambda resultado: resultado["distancia"])
        texto_camino = " \u2192 ".join(map(str, mejor["camino"]))
        texto_distancia = self.formatear_peso(mejor["distancia"])
        self.texto_resumen_ruta.set(
            f"Ruta mas corta general desde {mejor['origen']} hasta {mejor['destino']}: "
            f"{texto_camino}. Distancia minima: {texto_distancia}."
        )

    def explicar_camino(self, metodo, origen_id, destino_id, distancia, camino):
        """Explica por que se selecciono el camino minimo encontrado."""
        if not camino or math.isinf(distancia):
            return (
                "No existe un conjunto de aristas dirigidas que permita llegar "
                "desde el nodo inicial hasta este destino."
            )

        if origen_id == destino_id:
            return "El origen y el destino son el mismo nodo, por eso la distancia minima es 0."

        pesos = self.grafo.pesos_de_camino(camino)
        suma = self.formatear_peso(sum(pesos))
        suma_pesos = " + ".join(self.formatear_peso(peso) for peso in pesos)
        texto_camino = " \u2192 ".join(map(str, camino))
        peso_directo = self.grafo.obtener_peso_arista(origen_id, destino_id)

        if metodo == "Dijkstra":
            base = (
                "Dijkstra selecciono sucesivamente el nodo no visitado con menor "
                "distancia acumulada y actualizo predecesores hasta reconstruir "
                f"la ruta {texto_camino}. "
            )
        else:
            base = (
                "Floyd-Warshall comparo rutas directas contra rutas que pasan por "
                "nodos intermedios en su matriz de distancias y reconstruyo "
                f"la ruta {texto_camino}. "
            )

        if peso_directo is not None and len(camino) > 2 and sum(pesos) < peso_directo:
            return (
                f"{base}Se eligio este camino porque la suma de pesos es "
                f"{suma_pesos} = {suma}, menor que el camino directo "
                f"{origen_id} \u2192 {destino_id} = {self.formatear_peso(peso_directo)}."
            )

        return (
            f"{base}Se eligio este camino porque la suma total de los pesos es "
            f"{suma_pesos} = {suma}, siendo menor que otras rutas posibles "
            f"hacia el nodo {destino_id}."
        )

    def seleccionar_resultado(self, _evento):
        """Resalta la ruta de la fila seleccionada."""
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        resultado = self.resultados_por_fila.get(seleccion[0])

        if resultado is None:
            return

        self.mostrar_respuesta_resultado(resultado)
        self.mostrar_detalle_resultado(resultado)
        self.redibujar(camino_resaltado=resultado["camino"])

    def mostrar_detalle_general(self, resultados):
        """Muestra una descripcion inicial del conjunto de rutas calculadas."""
        origen_id = resultados[0]["origen"]
        metodo = resultados[0]["metodo"]
        metodos = sorted({resultado["metodo"] for resultado in resultados})
        alcanzables = [
            resultado
            for resultado in resultados
            if resultado["destino"] != origen_id
            and resultado["camino"]
            and not math.isinf(resultado["distancia"])
        ]

        if len(metodos) > 1:
            explicacion_metodo = (
                "Comparacion de metodos:\n"
                "Dijkstra calcula desde un solo nodo inicial, seleccionando sucesivamente "
                "el nodo no visitado con menor distancia acumulada. Floyd-Warshall calcula "
                "internamente una matriz con todos los pares de nodos y luego se leen las "
                "rutas que parten desde el nodo inicial.\n"
            )
        elif metodo == "Dijkstra":
            explicacion_metodo = (
                "Funcionamiento de Dijkstra:\n"
                "El algoritmo inicia en el nodo seleccionado, evalua distancias temporales "
                "hacia sus vecinos, elige sucesivamente el nodo no visitado con menor "
                "distancia acumulada, actualiza distancias cuando encuentra mejoras y guarda "
                "predecesores para reconstruir cada ruta.\n"
            )
        else:
            explicacion_metodo = (
                "Funcionamiento de Floyd-Warshall:\n"
                "El algoritmo calcula internamente una matriz de distancias minimas entre "
                "todos los pares de nodos. En esta interfaz se muestran solo los caminos "
                "que parten desde el nodo inicial seleccionado.\n"
            )

        texto = (
            f"Metodo usado: {', '.join(metodos)}\n"
            f"Nodo inicial: {origen_id}\n"
            f"Rutas alcanzables encontradas: {len(alcanzables)}\n\n"
            f"{explicacion_metodo}\n"
            "Selecciona una fila de la tabla para ver el detalle completo de esa ruta, "
            "incluyendo la suma de pesos y la explicacion del algoritmo."
        )
        self.escribir_detalle(texto)

    def mostrar_detalle_resultado(self, resultado, automatico=False):
        """Muestra el funcionamiento completo de una ruta seleccionada."""
        camino = resultado["camino"]
        distancia = resultado["distancia"]

        if not camino or math.isinf(distancia):
            texto_camino = "No existe ruta"
            texto_distancia = "INF"
        else:
            texto_camino = " \u2192 ".join(map(str, camino))
            texto_distancia = self.formatear_peso(distancia)

        titulo = "Ruta mas corta encontrada automaticamente" if automatico else "Ruta seleccionada"
        texto = (
            f"{titulo}\n"
            f"{'-' * len(titulo)}\n"
            f"Metodo: {resultado['metodo']}\n"
            f"Nodo inicial: {resultado['origen']}\n"
            f"Nodo destino: {resultado['destino']}\n"
            f"Distancia minima: {texto_distancia}\n"
            f"Ruta mas corta: {texto_camino}\n\n"
            f"Tiempo de ejecucion: {self.formatear_tiempo(resultado.get('tiempo', 0))}\n\n"
            f"Funcionamiento:\n{resultado['funcionamiento']}"
        )
        self.escribir_detalle(texto)

    def escribir_detalle(self, texto):
        """Escribe texto en el panel desplazable de funcionamiento."""
        self.txt_detalle_funcionamiento.configure(state=tk.NORMAL)
        self.txt_detalle_funcionamiento.delete("1.0", tk.END)
        self.txt_detalle_funcionamiento.insert(tk.END, texto)
        self.txt_detalle_funcionamiento.configure(state=tk.DISABLED)

    def mostrar_respuesta_resultado(self, resultado, automatico=False):
        """Muestra una respuesta textual clara para la ruta calculada."""
        origen_id = resultado["origen"]
        destino_id = resultado["destino"]
        metodo = resultado["metodo"]
        camino = resultado["camino"]
        distancia = resultado["distancia"]

        if not camino or math.isinf(distancia):
            self.texto_respuesta.set(
                f"{metodo}: no existe ruta desde el nodo {origen_id} hasta el nodo {destino_id}."
            )
            return

        texto_camino = " \u2192 ".join(map(str, camino))
        texto_distancia = self.formatear_peso(distancia)
        prefijo = "Ruta mas corta encontrada" if automatico else "Ruta seleccionada"
        self.texto_respuesta.set(
            f"{prefijo} ({metodo}) desde {origen_id} hasta {destino_id}: "
            f"{texto_camino}. Distancia minima: {texto_distancia}. "
            f"Tiempo: {self.formatear_tiempo(resultado.get('tiempo', 0))}."
        )

    def resaltar_arbol_caminos(self, caminos):
        """Resalta todas las aristas usadas por los caminos minimos."""
        aristas = set()

        for camino in caminos.values():
            for indice in range(len(camino) - 1):
                aristas.add((camino[indice], camino[indice + 1]))

        self.redibujar(aristas_resaltadas=aristas)

    def limpiar_grafo(self):
        """Limpia el grafo, el Canvas y la tabla."""
        self.grafo.limpiar()
        self.nodo_arista_origen = None
        self.ultimo_origen = None
        self.ultimos_caminos = {}
        self.ultimas_distancias = {}
        self.resultados_por_fila.clear()
        self.actualizar_combos_nodos()
        self.limpiar_resultados()
        self.redibujar()

    def limpiar_resultados(self):
        """Borra la tabla cuando cambia el grafo."""
        self.tabla.delete(*self.tabla.get_children())
        self.ultimo_origen = None
        self.ultimos_caminos = {}
        self.ultimas_distancias = {}
        self.resultados_por_fila.clear()
        self.texto_resumen_ruta.set("")
        self.texto_respuesta.set("")
        self.escribir_detalle(
            "Calcula los caminos mas cortos y selecciona una fila para ver aqui la explicacion completa."
        )

    def redibujar(self, camino_resaltado=None, aristas_resaltadas=None):
        """Redibuja todos los nodos y aristas."""
        self.canvas.delete("all")
        camino_resaltado = camino_resaltado or []
        aristas_resaltadas = aristas_resaltadas or set()

        for arista in self.grafo.aristas:
            clave = (arista.origen.identificador, arista.destino.identificador)
            resaltada = clave in aristas_resaltadas or self.arista_en_camino(
                clave,
                camino_resaltado,
            )
            self.dibujar_arista(arista, resaltada)

        for nodo in self.grafo.nodos.values():
            seleccionado = (
                self.nodo_arista_origen is not None
                and nodo.identificador == self.nodo_arista_origen.identificador
            )
            resaltado = nodo.identificador in camino_resaltado
            self.dibujar_nodo(nodo, seleccionado, resaltado)

    def dibujar_nodo(self, nodo, seleccionado=False, resaltado=False):
        """Dibuja un nodo circular numerado."""
        color = self.COLOR_NODO

        if seleccionado:
            color = self.COLOR_NODO_SELECCIONADO
        elif resaltado:
            color = self.COLOR_RUTA

        x0 = nodo.x - self.RADIO_NODO
        y0 = nodo.y - self.RADIO_NODO
        x1 = nodo.x + self.RADIO_NODO
        y1 = nodo.y + self.RADIO_NODO

        self.canvas.create_oval(
            x0,
            y0,
            x1,
            y1,
            fill=color,
            outline="#0d47a1",
            width=2,
        )
        self.canvas.create_text(
            nodo.x,
            nodo.y,
            text=str(nodo.identificador),
            fill="white",
            font=("Segoe UI", 11, "bold"),
        )

    def dibujar_arista(self, arista, resaltada=False):
        """Dibuja una arista dirigida como curva tipo parabola con flecha y peso."""
        color = self.COLOR_RUTA if resaltada else self.COLOR_ARISTA
        ancho = 4 if resaltada else 2
        puntos_curva, punto_peso = self.calcular_puntos_arista(arista)
        coordenadas = []

        for punto in puntos_curva:
            coordenadas.extend(punto)

        self.canvas.create_line(
            *coordenadas,
            arrow=tk.LAST,
            width=ancho,
            fill=color,
            smooth=False,
        )

        texto = self.formatear_peso(arista.peso)
        texto_id = self.canvas.create_text(
            punto_peso[0],
            punto_peso[1],
            text=texto,
            fill=color,
            font=("Segoe UI", 9, "bold"),
        )
        x0, y0, x1, y1 = self.canvas.bbox(texto_id)
        self.canvas.create_rectangle(
            x0 - 6,
            y0 - 4,
            x1 + 6,
            y1 + 4,
            fill="#fbfcfe",
            outline="#cfd8dc",
        )
        self.canvas.tag_raise(texto_id)

    def calcular_puntos_arista(self, arista):
        """Calcula los puntos de una parabola y la posicion visible del peso."""
        dx = arista.destino.x - arista.origen.x
        dy = arista.destino.y - arista.origen.y
        distancia = math.hypot(dx, dy) or 1
        ux = dx / distancia
        uy = dy / distancia
        px = -uy
        py = ux

        curvatura = self.obtener_curvatura_arista(arista)

        inicio = (
            arista.origen.x + ux * self.RADIO_NODO,
            arista.origen.y + uy * self.RADIO_NODO,
        )
        fin = (
            arista.destino.x - ux * self.RADIO_NODO,
            arista.destino.y - uy * self.RADIO_NODO,
        )
        control = (
            (inicio[0] + fin[0]) / 2 + px * curvatura,
            (inicio[1] + fin[1]) / 2 + py * curvatura,
        )
        puntos_curva = [
            self.punto_curva_cuadratica(inicio, control, fin, paso / 24)
            for paso in range(25)
        ]
        punto_peso = self.punto_curva_cuadratica(inicio, control, fin, 0.5)
        return puntos_curva, punto_peso

    def obtener_curvatura_arista(self, arista):
        """Separa aristas opuestas para que no se encimen ni crucen igual."""
        origen_id = arista.origen.identificador
        destino_id = arista.destino.identificador
        existe_inversa = any(
            otra.origen.identificador == destino_id
            and otra.destino.identificador == origen_id
            for otra in self.grafo.aristas
        )

        if existe_inversa:
            return 30

        return 10

    @staticmethod
    def punto_curva_cuadratica(inicio, control, fin, t):
        """Obtiene un punto de una curva cuadratica tipo parabola."""
        u = 1 - t
        x = u * u * inicio[0] + 2 * u * t * control[0] + t * t * fin[0]
        y = u * u * inicio[1] + 2 * u * t * control[1] + t * t * fin[1]
        return x, y

    def obtener_nodo_en_posicion(self, x, y):
        """Devuelve el nodo que esta bajo el clic."""
        for nodo in reversed(list(self.grafo.nodos.values())):
            if math.hypot(nodo.x - x, nodo.y - y) <= self.RADIO_NODO:
                return nodo
        return None

    def posicion_libre(self, x, y):
        """Evita que los nodos se encimen demasiado."""
        for nodo in self.grafo.nodos.values():
            if math.hypot(nodo.x - x, nodo.y - y) < self.RADIO_NODO * 2 + 8:
                return False
        return True

    def actualizar_combos_nodos(self):
        """Actualiza la lista de nodos iniciales."""
        valores = [str(nodo_id) for nodo_id in sorted(self.grafo.nodos)]
        self.combo_origen["values"] = valores

        if valores:
            if self.nodo_inicial.get() not in valores:
                self.nodo_inicial.set(valores[0])
        else:
            self.nodo_inicial.set("")

    @staticmethod
    def arista_en_camino(clave, camino):
        """Indica si una arista pertenece al camino resaltado."""
        return any(clave == (camino[i], camino[i + 1]) for i in range(len(camino) - 1))

    @staticmethod
    def formatear_peso(valor):
        """Muestra enteros sin decimales y decimales con dos cifras."""
        if float(valor).is_integer():
            return str(int(valor))
        return f"{valor:.2f}"

    @staticmethod
    def formatear_tiempo(valor_ms):
        """Muestra el tiempo de ejecucion en milisegundos."""
        return f"{valor_ms:.4f} ms"


if __name__ == "__main__":
    ventana = tk.Tk()
    app = SimuladorGrafos(ventana)
    ventana.mainloop()
