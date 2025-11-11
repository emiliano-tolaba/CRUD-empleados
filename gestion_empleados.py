# gestion_empleados.py

# Importamos las librerías necesarias
# 🎨 Interfaz gráfica con Tkinter
import tkinter as tk    # Módulo base de Tkinter
from tkinter import ttk, messagebox, filedialog # Widgets avanzados, cuadros de diálogo y selector de archivos

# 📦 Manejo de datos y archivos
import json     # Para leer y escribir archivos JSON
import os       # Para verificar existencia de archivos y rutas
import re       # Expresiones regulares (validación de email, etc.)
import random   # Generación de datos aleatorios (nombres, edades, etc.)
import string   # Utilidades para manipular cadenas (como generar teléfonos aleatorios)
import logging  # Registro de eventos, errores y acciones del usuario

# 🧠 Tipado y anotaciones
from typing import List, Dict, Optional # Tipos para mejorar legibilidad y autocompletado

# 📊 Visualización de datos
import matplotlib.pyplot as plt         # Tipos para mejorar legibilidad y autocompletado

# Configuramos el sistema de logs
logging.basicConfig(filename='agenda.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Definimos constantes globales
JSON_FILE = "List_Empleados.json"
RESULTADOS_POR_PAGINA = 15  # configurable
FUENTE = "Century Gothic"   # Fuente de texto

def validar_email(email: str) -> bool:
    """
    Valida que una dirección de correo electrónico tenga formato correcto.
    
    Args:
        email (str): La dirección de correo a validar
        
    Returns:
        bool: True si el formato es válido, False en caso contrario
    """
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

def validar_telefono(telefono: str) -> bool:
    """
    Valida que un número de teléfono contenga exactamente 10 dígitos numéricos.
    
    Args:
        telefono (str): El número de teléfono a validar
        
    Returns:
        bool: True si el formato es válido, False en caso contrario
    """
    return re.match(r"^\d{10}$", telefono) is not None

def generar_empleado_aleatorio(id_base: int) -> Dict:
    """
    Genera un diccionario con datos de empleado aleatorios pero válidos.
    
    Args:
        id_base (int): Base numérica para generar el ID del empleado
        
    Returns:
        Dict: Diccionario con todos los campos de un empleado generados aleatoriamente
    """

    # Listas de nombres y puestos disponibles para la generación aleatoria
    nombres = ["Ana", "Luis", "Carlos", "María", "Jorge", "Lucía", "Lucas", "Martin", "Julio", "Ernesto", "Camila", "Sofía", "Daiana"]
    # Se genera un nombre completo combinando dos nombres aleatorios
    puestos = ["Ventas", "Marketing", "Soporte", "Desarrollo", "RRHH",]
    generos = ["Masculino", "Femenino"]
    
    nombre = random.choice(nombres) + " " + random.choice(nombres)
    edad = random.randint(18, 65)
    genero = random.choice(generos)
    telefono = ''.join(random.choices(string.digits, k=10))
    # Email generado a partir del nombre completo, sin espacios y en minúsculas
    email = f"{nombre.replace(' ', '').lower()}@empresa.com"
    puesto = random.choice(puestos)
    salario = str(random.randint(3000, 15000))
    # Se construye y retorna el diccionario con todos los datos del empleado
    return{
        "id": str(id_base),
        "full_name": nombre,
        "age": str(edad),
        "gender": genero,
        "phone": telefono,
        "email": email,
        "position": puesto,
        "salary": salario
    }

def cargar_empleados() -> List[Dict]:
    """
    Carga la lista de empleados desde el archivo JSON especificado.
    
    Returns:
        List[Dict]: Lista de diccionarios con datos de empleados, o lista vacía si hay error
    """
    # Verifica si el archivo JSON existe antes de intentar abrirlo
    if not os.path.exists(JSON_FILE):
        logging.warning("Archivo JSON no encontrado.")  # Registra advertencia si el archivo no está disponible
        return []   # Retorna lista vacía si no hay archivo
    try:
        # Intenta abrir y cargar el contenido del archivo JSON
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            return json.load(f) # Retorna la lista de empleados como una lista de diccionarios
    except Exception as e:
        # Captura cualquier error durante la lectura o el parseo del archivo
        logging.error(f"Error al cargar JSON: {e}") # Registra el error con detalles
        return []   # Retorna lista vacía en caso de fallo


class Aplicacion(tk.Tk):
    """
    Clase principal de la aplicación de gestión de empleados.
    
    Hereda de tk.Tk y gestiona toda la interfaz gráfica y funcionalidad
    del sistema de gestión de empleados.
    """

    def __init__(self):
        """
        Inicializa la aplicación principal con configuración básica.
        """
        super().__init__()  # Llama al constructor de la clase base (Tk)
        self.title("Gestión de Empleados")  # Establece el título de la ventana
        self.geometry("900x600")  # Define el tamaño inicial de la ventana
        self.empleados = cargar_empleados()  # Carga los empleados desde el archivo JSON
        self.crear_menu()  # Crea el menú lateral con las opciones disponibles
        self.crear_panel_principal()  # Inicializa el panel principal donde se mostrarán los contenidos

    def crear_menu(self):
        """
        Crea y configura el menú lateral con todas las opciones disponibles.
        """
        # Crea un frame lateral para el menú, con fondo oscuro
        self.menu_frame = tk.Frame(self, bg="#2c3e50")
        self.menu_frame.pack(side="left", fill="y") # Lo posiciona a la izquierda y lo extiende verticalmente

        # Lista de opciones del menú, cada una con su texto y función asociada 
        opciones = [
            ("Crear empleado", self.crear_empleado),
            ("Buscar empleado", self.buscar_empleado),
            ("Actualizar empleado", self.actualizar_empleado),
            ("Eliminar empleado", self.eliminar_empleado),
            ("Generar empleados", self.generar_empleados),
            ("Mostrar empleados", self.mostrar_empleados),
            ("Gráficos", self.mostrar_graficos),
            ("Guardar agenda", self.guardar_agenda),
            ("Recuperar última agenda", self.recuperar_agenda),
            ("Salir", self.salir_app)
        ]

        # Crea un botón por cada opción del menú y lo agrega al frame
        for texto, comando in opciones:
            btn = tk.Button(
                self.menu_frame,
                text=texto,             # Texto visible en el botón
                command=comando,        # Función que se ejecuta al hacer clic
                bg="#2980b9",           # Color de fondo del botón
                fg="white",             # Color del texto
                activebackground="#3498db",  # Color al pasar el mouse
                font=(FUENTE, 12),      # Fuente y tamaño del texto
                width=25)                # Ancho del botón
            btn.pack(pady=5)            # Espaciado vertical entre botones

    def crear_panel_principal(self):
        """
        Crea el panel principal donde se mostrarán los diferentes contenidos.
        Este panel es donde se insertan las vistas dinámicas (formularios, listados, gráficos, etc.).
        """
        # Se crea un frame principal con fondo gris claro para alojar los contenidos dinámicos
        self.panel = tk.Frame(self, bg="#ecf0f1")  # gris claro
        # El panel se posiciona a la derecha, se expande en ambas direcciones y ocupa todo el espacio disponible
        self.panel.pack(side="right", fill="both", expand=True)

    def limpiar_panel(self):
        """
        Elimina todos los widgets del panel principal para preparar nuevo contenido.
        """
        # Itera sobre todos los widgets hijos del panel principal
        for widget in self.panel.winfo_children():
            widget.destroy()    # Elimina cada widget del panel para dejarlo vacío

    def crear_empleado(self):
        """
        Muestra la interfaz para crear un nuevo empleado con validación de datos.
        """
        self.limpiar_panel()
        tk.Label(self.panel, text="Crear nuevo empleado", font=(FUENTE, 16)).pack(pady=10)  # Título del formulario

        # Campos requeridos para crear un empleado
        campos = ["Nombre completo", "Edad", "Género", "Teléfono (10 dígitos)", "Email", "Puesto", "Salario"]
        entradas = {}   # Diccionario para almacenar las entradas de cada campo

        # Crea etiquetas y campos de entrada para cada dato
        for campo in campos:
            tk.Label(self.panel, text=campo, font=(FUENTE, 12), fg="#2c3e50").pack()
            entrada = tk.Entry(self.panel, font=(FUENTE, 12), bg="#ffffff", fg="#2c3e50", relief="solid", bd=1)
            entrada.pack()
            entradas[campo] = entrada   # Asocia el campo con su entrada correspondiente

        def guardar():
            """
            Valida y guarda los datos del nuevo empleado en la lista.
            """
            # Obtiene los valores ingresados por el usuario
            nombre = entradas["Nombre completo"].get().lower()
            edad = entradas["Edad"].get()
            genero = entradas["Género"].get().lower()
            telefono = entradas["Teléfono (10 dígitos)"].get()
            email = entradas["Email"].get().lower()
            puesto = entradas["Puesto"].get().lower()
            salario = entradas["Salario"].get()

            # Validaciones básicas de los datos ingresados
            if not nombre or not edad.isdigit() or genero not in ["masculino", "femenino"]:
                messagebox.showerror("Error", "Datos personales inválidos.")
                return
            if not validar_telefono(telefono):
                messagebox.showerror("Error", "Teléfono inválido.")
                return
            if not validar_email(email):
                messagebox.showerror("Error", "Email inválido.")
                return
            if not salario.isdigit():
                messagebox.showerror("Error", "Salario inválido.")
                return

            # Crea el nuevo diccionario de empleado
            nuevo = {
                "id": str(len(self.empleados) + 1000),  # ID generado automáticamente
                "full_name": nombre,
                "age": edad,
                "gender": genero,
                "phone": telefono,
                "email": email,
                "position": puesto,
                "salary": salario
            }

            self.empleados.append(nuevo)  # Agrega el nuevo empleado a la lista
            logging.info(f"Empleado creado: {nombre}")  # Registra el evento en el log
            messagebox.showinfo("Éxito", "Empleado creado correctamente.")  # Muestra confirmación
            self.mostrar_empleados()  # Actualiza la vista con la lista de empleados

        # Botón para guardar el nuevo empleado
        tk.Button(self.panel, text="Guardar empleado", command=guardar,
            bg="green", fg="white", font=(FUENTE, 12)).pack(pady=10)
    
    def buscar_empleado(self):
        """
        Muestra interfaz para buscar empleados por nombre, teléfono o email con paginación.
        """
        # Si no hay empleados cargados, muestra advertencia y detiene la función
        if not self.empleados:
            messagebox.showwarning("Sin datos", "No hay empleados cargados para buscar.")
            return

        self.limpiar_panel()
        # Título y descripción del campo de búsqueda
        tk.Label(self.panel, text="Buscar empleado", font=(FUENTE, 16)).pack(pady=10)
        tk.Label(self.panel, text="Buscar por nombre, teléfono o email:", font=(FUENTE, 12)).pack()

        # Campo de entrada para el término de búsqueda
        entrada = tk.Entry(self.panel, font=(FUENTE, 12))
        entrada.pack(pady=5)

        # Frame donde se mostrarán los resultados filtrados
        resultado_frame = tk.Frame(self.panel)
        resultado_frame.pack(fill="both", expand=True)

        # Frame para los botones de navegación (paginación)
        nav_frame = tk.Frame(self.panel)
        nav_frame.pack(pady=10)

        pagina_actual = tk.IntVar(value=0)  # Variable para rastrear la página actual
        empleados_filtrados = []  # Lista que almacenará los resultados filtrados

        def mostrar_pagina():
            """
            Muestra una página específica de resultados con navegación.
            """
            # Limpia los resultados y botones anteriores
            for widget in resultado_frame.winfo_children():
                widget.destroy()
            for widget in nav_frame.winfo_children():
                widget.destroy()

            # Calcula el rango de empleados a mostrar en la página actual
            inicio = pagina_actual.get() * RESULTADOS_POR_PAGINA
            fin = inicio + RESULTADOS_POR_PAGINA
            pagina = empleados_filtrados[inicio:fin]

            # Muestra cada empleado en la página actual
            for emp in pagina:
                texto = f'{emp["id"]} - {emp["full_name"]} - {emp["age"]} - {emp["gender"]} - {emp["phone"]} - {emp["position"]} - {emp["email"]}'
                tk.Label(resultado_frame, text=texto, font=(FUENTE, 11), anchor="w").pack(fill="x", padx=10, pady=2)

            # Botón para ir a la página anterior
            def anterior():
                """Navega a la página anterior de resultados."""
                if pagina_actual.get() > 0:
                    pagina_actual.set(pagina_actual.get() - 1)
                    mostrar_pagina()

            # Botón para ir a la página siguiente
            def siguiente():
                """Navega a la página siguiente de resultados."""
                if fin < len(empleados_filtrados):
                    pagina_actual.set(pagina_actual.get() + 1)
                    mostrar_pagina()

            # Botones de navegación
            tk.Button(nav_frame, text="Anterior", command=anterior).pack(side="left", padx=5)
            tk.Button(nav_frame, text="Siguiente", command=siguiente).pack(side="left", padx=5)

        def realizar_busqueda():
            """
            Ejecuta la búsqueda según el criterio ingresado y muestra resultados.
            """
            query = entrada.get().lower()   # Obtiene el texto ingresado y lo convierte a minúsculas para búsqueda flexible

            # Filtra empleados cuyo nombre, teléfono o email contengan el texto buscado
            resultados = [e for e in self.empleados if
                        query in e["full_name"].lower() or
                        query in e["phone"] or
                        query in e["email"].lower()]

            nonlocal empleados_filtrados  # Permite modificar la variable externa dentro de esta función
            empleados_filtrados = resultados if resultados else self.empleados  # Si no hay coincidencias, se muestran todos
            pagina_actual.set(0)  # Reinicia la paginación al comienzo

            # Limpiar resultados y navegación
            for widget in resultado_frame.winfo_children():
                widget.destroy()
            for widget in nav_frame.winfo_children():
                widget.destroy()

            # Mostrar mensaje si no hubo coincidencias
            if not resultados:
                messagebox.showinfo("Aviso", "No se encontró información. Mostrando todos los empleados.")

            mostrar_pagina()    # Renderiza la primera página de resultados filtrados

        # Botón para ejecutar la búsqueda
        tk.Button(self.panel, text="Buscar", command=realizar_busqueda,
                bg="blue", fg="white", font=(FUENTE, 12)).pack(pady=10)

        
    def guardar_empleados(self) -> bool:
        """
        Guarda la lista actual de empleados al archivo JSON.
        
        Returns:
            bool: True si la operación fue exitosa, False en caso contrario
        """
        try:
            # Abre el archivo JSON en modo escritura y guarda la lista de empleados con formato legible
            with open(JSON_FILE, "w", encoding="utf-8") as f:
                json.dump(self.empleados, f, indent=4, ensure_ascii=False)
            logging.info("Agenda guardada correctamente.")  # Log de éxito
            return True
        except Exception as e:
            # Si ocurre un error durante la escritura, se registra y se retorna False
            logging.error(f"Error al guardar JSON: {e}")
            return False

    def actualizar_empleado(self):
        """
        Muestra interfaz para actualizar datos de un empleado existente por ID.
        """
        # Verifica si hay empleados cargados
        if not self.empleados:
            messagebox.showwarning("Sin datos", "No hay empleados cargados para actualizar.")
            return

        self.limpiar_panel()    # Limpia el panel antes de mostrar la interfaz

        # Título e instrucción
        tk.Label(self.panel, text="Actualizar empleado", font=(FUENTE, 16)).pack(pady=10)
        tk.Label(self.panel, text="Ingrese ID del empleado a actualizar:", font=(FUENTE, 12)).pack()

        # Campo para ingresar el ID
        entrada_id = tk.Entry(self.panel, font=(FUENTE, 12))
        entrada_id.pack(pady=5)

        # Contenedor donde se mostrará el formulario con los datos actuales
        contenedor_formulario = tk.Frame(self.panel)
        contenedor_formulario.pack(pady=10, fill="x")

        def buscar_y_mostrar():
            """
            Busca el empleado por ID y muestra formulario con sus datos actuales.
            """
            # Limpia cualquier formulario anterior
            for widget in contenedor_formulario.winfo_children():
                widget.destroy()

            emp_id = entrada_id.get()
            # Busca el empleado por ID
            empleado = next((e for e in self.empleados if e["id"] == emp_id), None)
            if not empleado:
                messagebox.showerror("Error", "Empleado no encontrado.")
                return

            # Campos personales
            tk.Label(contenedor_formulario, text="Nombre completo:", font=(FUENTE, 12)).pack()
            full_name = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            full_name.insert(0, empleado["full_name"])
            full_name.pack(pady=2)

            tk.Label(contenedor_formulario, text="Edad:", font=(FUENTE, 12)).pack()
            age = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            age.insert(0, empleado["age"])
            age.pack(pady=2)

            tk.Label(contenedor_formulario, text="Género:", font=(FUENTE, 12)).pack()
            gender = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            gender.insert(0, empleado["gender"])
            gender.pack(pady=2)

            tk.Label(contenedor_formulario, text="Teléfono:", font=(FUENTE, 12)).pack()
            phone = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            phone.insert(0, empleado["phone"])
            phone.pack(pady=2)

            tk.Label(contenedor_formulario, text="Email:", font=(FUENTE, 12)).pack()
            email = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            email.insert(0, empleado["email"])
            email.pack(pady=2)

            # Campos laborales
            tk.Label(contenedor_formulario, text="Puesto:", font=(FUENTE, 12)).pack()
            position = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            position.insert(0, empleado["position"])
            position.pack(pady=2)

            tk.Label(contenedor_formulario, text="Salario:", font=(FUENTE, 12)).pack()
            salary = tk.Entry(contenedor_formulario, font=(FUENTE, 12))
            salary.insert(0, empleado["salary"])
            salary.pack(pady=2)

            def guardar_actualizacion():
                """
                Valida y guarda los cambios realizados en los datos del empleado.
                """
                # Validaciones
                if not salary.get().isdigit():
                    messagebox.showerror("Error", "Salario inválido.")
                    return
                if not validar_telefono(phone.get()):
                    messagebox.showerror("Error", "Teléfono inválido.")
                    return
                if not validar_email(email.get()):
                    messagebox.showerror("Error", "Email inválido.")
                    return

                # Actualiza los campos del empleado
                empleado["full_name"] = full_name.get()
                empleado["age"] = age.get()
                empleado["gender"] = gender.get()
                empleado["phone"] = phone.get()
                empleado["email"] = email.get()
                empleado["position"] = position.get()
                empleado["salary"] = salary.get()

                logging.info(f"Empleado {emp_id} actualizado.") # Log de éxito
                messagebox.showinfo("Éxito", "Datos del empleado actualizados correctamente.")
                self.actualizar_empleado()  # Reinicia la pantalla para permitir otra edición

            # Botón para guardar los cambios
            tk.Button(contenedor_formulario, text="Guardar cambios", command=guardar_actualizacion,
                    bg="green", fg="white", font=(FUENTE, 12)).pack(pady=10)
            
            # Botón para buscar y mostrar el formulario de edición
        tk.Button(self.panel, text="Buscar empleado", command=buscar_y_mostrar,
                bg="blue", fg="white", font=(FUENTE, 12)).pack(pady=10)

    def eliminar_empleado(self):
        """
        Muestra interfaz para eliminar un empleado por ID con confirmación.
        """
        # Verifica si hay empleados cargados
        if not self.empleados:
                messagebox.showwarning("Sin datos", "No hay empleados cargados para eliminar.")
                return
        self.limpiar_panel()    # Limpia el panel antes de mostrar la interfaz
        
        # Título e instrucción
        tk.Label(self.panel, text="Eliminar empleado", font=(FUENTE, 16)).pack(pady=10)
        tk.Label(self.panel, text="Ingrese ID del empleado a eliminar:", font=(FUENTE, 12)).pack()

        # Campo para ingresar el ID
        entrada_id = tk.Entry(self.panel, font=(FUENTE, 12))
        entrada_id.pack(pady=5)

        def eliminar():
            """
            Elimina el empleado especificado tras confirmación del usuario.
            """
            emp_id = entrada_id.get()
            # Buscamos el empleado por ID
            empleado = next((e for e in self.empleados if e["id"] == emp_id), None)
            if not empleado:
                messagebox.showerror("Error", "Empleado no encontrado.")
                return
            # Confirmamos antes de eliminar
            confirmar = messagebox.askyesno("Confirmar", f"¿Eliminar a {empleado['full_name']}?")
            if confirmar:
                self.empleados.remove(empleado) # Elimina el empleado de la lista
                logging.info(f"Empleado eliminado: {empleado['full_name']} (ID: {emp_id})")
                messagebox.showinfo("Éxito", "Empleado eliminado.")
                self.mostrar_empleados()    # Actualiza la vista con la lista actualizada

        # Botón para ejecutar la eliminación
        tk.Button(self.panel, text="Eliminar", command=eliminar,
                bg="red", fg="white", font=(FUENTE, 12)).pack(pady=10)

    def generar_empleados(self):
        """
        Muestra interfaz para generar empleados aleatorios en cantidad especificada.
        """
        self.limpiar_panel()    # Limpia el panel antes de mostrar la interfaz

        # Título e instrucción
        tk.Label(self.panel, text="Generar empleados aleatorios", font=(FUENTE, 16)).pack(pady=10)
        tk.Label(self.panel, text="¿Cuántos empleados desea generar?", font=(FUENTE, 12)).pack()

        # Campo para ingresar la cantidad
        entrada = tk.Entry(self.panel, font=(FUENTE, 12))
        entrada.pack(pady=5)

        def generar():
            """
            Genera la cantidad especificada de empleados aleatorios.
            """
            cantidad = entrada.get()
            if not cantidad.isdigit():
                messagebox.showerror("Error", "Ingrese un número válido.")
                return
            
            cantidad = int(cantidad)

            # Solicita confirmación antes de generar
            confirmar = messagebox.askyesno("Confirmar", f"¿Generar {cantidad} empleados aleatorios?")
            if confirmar:
                id_base = len(self.empleados) + 1000    # Base para generar IDs únicos
                for i in range(cantidad):
                    nuevo = generar_empleado_aleatorio(id_base + i)
                    self.empleados.append(nuevo)    # Agrega cada nuevo empleado a la lista
                
                logging.info(f"{cantidad} empleados generados automáticamente.")
                messagebox.showinfo("Éxito", f"{cantidad} empleados generados.")
                self.mostrar_empleados()    # Actualiza la vista con los nuevos empleados

        # Botón para ejecutar la generación
        tk.Button(self.panel, text="Generar", command=generar,
                    bg="purple", fg="white", font=(FUENTE, 12)).pack(pady=10)

    def mostrar_empleados(self):
        """
        Muestra la lista completa de empleados con sistema de paginación.
        """
        
        # Verifica si hay empleados cargados
        if not self.empleados:
                messagebox.showwarning("Sin datos", "No hay empleados cargados para listar.")
                return
        
        self.limpiar_panel()     # Limpia el panel antes de mostrar la lista
        
        # Título de la sección
        tk.Label(self.panel, text="Lista de empleados", font=(FUENTE, 16)).pack(pady=10)

        # Frame donde se mostrarán los empleados
        frame_lista = tk.Frame(self.panel)
        frame_lista.pack(fill="both", expand=True)

        # Frame para los botones de navegación
        nav = tk.Frame(self.panel)
        nav.pack(pady=10)
        
        # Variable para rastrear la página actual
        pagina_actual = tk.IntVar(value=0)

        def mostrar_pagina():
            """
            Muestra una página específica de la lista de empleados con navegación.
            """                    
            # Limpiar lista de empleados
            for widget in frame_lista.winfo_children():
                widget.destroy()

            # Limpiar botones de navegación
            for widget in nav.winfo_children():
                widget.destroy()

            # Calcula el rango de empleados a mostrar en esta página
            inicio = pagina_actual.get() * RESULTADOS_POR_PAGINA
            fin = inicio + RESULTADOS_POR_PAGINA
            pagina = self.empleados[inicio:fin]

            # Muestra cada empleado en la página actual
            for emp in pagina:
                texto = f'{emp["id"]} - {emp["full_name"]} - {emp["age"]} - {emp["gender"]} - {emp["phone"]} - {emp["position"]} - {emp["email"]}'
                tk.Label(frame_lista, text=texto, font=(FUENTE, 11), anchor="w").pack(fill="x", padx=10, pady=2)

            # Botón para ir a la página anterior
            def anterior():
                """Navega a la página anterior de la lista."""
                if pagina_actual.get() > 0:
                    pagina_actual.set(pagina_actual.get() - 1)
                    mostrar_pagina()

            # Botón para ir a la página siguiente
            def siguiente():
                """Navega a la página siguiente de la lista."""
                if fin < len(self.empleados):
                    pagina_actual.set(pagina_actual.get() + 1)
                    mostrar_pagina()

            # Botones de navegación
            tk.Button(nav, text="Anterior", command=anterior).pack(side="left", padx=5)
            tk.Button(nav, text="Siguiente", command=siguiente).pack(side="left", padx=5)

        mostrar_pagina()    # Muestra la primera página al iniciar

    def mostrar_graficos(self):
        """
        Genera y muestra diversos gráficos estadísticos basados en los datos de empleados.
        """
        # Verifica si hay empleados cargados
        if not self.empleados:
            messagebox.showwarning("Sin datos", "No hay empleados cargados para generar gráficos.")
            return

        self.limpiar_panel() # Limpia el panel antes de mostrar los gráficos
        tk.Label(self.panel, text="Gráficos de empleados", font=(FUENTE, 16)).pack(pady=10)

        # Inicializa estructuras para recolectar datos
        puestos = {}  # Conteo por puesto
        generos = {"Masculino": 0, "Femenino": 0}  # Conteo por género
        edades = []  # Lista de edades

        # Recorre empleados y acumula datos
        for emp in self.empleados:
            puestos[emp["position"]] = puestos.get(emp["position"], 0) + 1
            generos[emp["gender"]] = generos.get(emp["gender"], 0) + 1
            edades.append(int(emp["age"]))

        
        def exportar(fig, nombre):
            """
            Exporta un gráfico a archivo de imagen con confirmación de sobrescritura.

            Args:
                fig: Figura de matplotlib a exportar
                nombre (str): Nombre del archivo de destino
            """
            try:
                fig.savefig(nombre) # Guarda la imagen
                if os.path.exists(nombre):
                    # Confirma si se desea sobrescribir el archivo existente
                    confirmar = messagebox.askyesno("Confirmar", f"El archivo {nombre} ya existe. ¿Desea sobrescribirlo?")
                    if not confirmar:
                        return
                messagebox.showinfo("Exportado", f"Gráfico guardado como {nombre}")
                logging.info(f"Gráfico exportado: {nombre}")
            except Exception as e:
                logging.error(f"Error al exportar gráfico: {e}")
                messagebox.showerror("Error", "No se pudo exportar el gráfico.")

        def grafico_empleado_puesto():
            """
            Genera gráfico de barras horizontales mostrando cantidad de empleados por puesto.
            """
            fig, ax = plt.subplots()    # Crea figura y eje
            ax.barh(list(           # Dibuja barras horizontales
                puestos.keys()),    # Nombres de los puestos
                list(puestos.values()),  # Cantidad de empleados por puesto
                color="skyblue")    # Color suave para mejor lectura
            ax.set_title("Empleados por Puesto")    # Título del gráfico
            plt.tight_layout()          # Ajusta el layout para evitar superposición
            plt.show()                  # Muestra el gráfico en pantalla
            exportar(fig, "grafico_empleados_puestos.png")  # Exporta como imagen

        # Agrupa salarios por puesto
        salarios_por_puesto = {}
        for emp in self.empleados:
            puesto = emp["position"]
            salario = int(emp["salary"])
            if puesto not in salarios_por_puesto:
                salarios_por_puesto[puesto] = []
            salarios_por_puesto[puesto].append(salario)

        # Calcula promedios por puesto
        puestos_salario = list(salarios_por_puesto.keys())  # Lista de puestos
        promedios_salario = [sum(s)/len(s) for s in salarios_por_puesto.values()]   # Promedio por grupo

        def grafico_salario_puesto():
            """
            Genera gráfico lineal mostrando el salario promedio por puesto.
            """
            fig, ax = plt.subplots()
            ax.plot(                # Dibuja línea con puntos
                puestos_salario,    # Eje X: puestos
                promedios_salario,  # Eje Y: salarios promedio
                marker='o',         # Estilo visual
                linestyle='-',
                color='teal')   
            ax.set_title("Salario promedio por puesto")
            ax.set_xlabel("Puesto")
            ax.set_ylabel("Salario promedio ($)")
            ax.grid(True)   # Agrega cuadrícula para facilitar lectura
            plt.tight_layout()
            plt.show()
            exportar(fig, "grafico_salario_promedio_por_puesto.png")

        def grafico_generos():
            """
            Genera gráfico de torta mostrando distribución porcentual por género.
            """
            fig, ax = plt.subplots()    
            ax.pie(# Dibuja gráfico circular
                list(generos.values()), # Valores: cantidad por género
                labels=list(generos.keys()), # Etiquetas: "Masculino", "Femenino"
                autopct="%1.1f%%", # Muestra porcentaje con 1 decimal
                colors=["lightgreen", "lightcoral"]) # Colores diferenciados
            
            ax.set_title("% Distribución de género")
            plt.tight_layout()
            plt.show()
            exportar(fig, "grafico_generos.png")

        def grafico_edades():
            """
            Genera histograma mostrando la distribución de edades de los empleados.
            """
            fig, ax = plt.subplots()
            edades.sort()   # Ordena edades para mejor visualización

            ax.set_title("Distribución de edades")
            ax.set_xlabel("Edad")
            ax.set_ylabel("Empleados")

            ax.hist(# Dibuja histograma
                edades,
                bins=10,    # Agrupa en 10 rangos
                color="purple",
                orientation="vertical")
            plt.tight_layout()
            plt.show()
            exportar(fig, "grafico_edades.png")

        def grafico_combinado():
            """
            Genera un gráfico combinado con 4 subgráficos diferentes.
            """
            fig, axs = plt.subplots(2, 2, figsize=(10, 8))  # Crea matriz 2x2 de subplots

            # Panel 1: Empleados por puesto (barras horizontales)
            axs[0, 0].barh(list(puestos.keys()), list(puestos.values()), color="skyblue")
            axs[0, 0].set_title("Empleados por Puesto")

            # Panel 2: Salario promedio por puesto (gráfico lineal)
            axs[0, 1].plot(puestos_salario, promedios_salario, marker='o', linestyle='-', color='teal')
            axs[0, 1].set_title("Salario Promedio por Puesto")
            axs[0, 1].set_xlabel("Puesto")
            axs[0, 1].set_ylabel("Salario ($)")
            axs[0, 1].grid(True)

            # Panel 3: Distribución de género (torta)
            axs[1, 0].pie(list(generos.values()), labels=list(generos.keys()), autopct="%1.1f%%", colors=["lightgreen", "lightcoral"])
            axs[1, 0].set_title("% Distribución de Género")

            # Panel 4: Distribución de edades (histograma)
            axs[1, 1].hist(edades, bins=10, color="purple", orientation="vertical")
            axs[1, 1].set_title("Distribución de Edades")
            axs[1, 1].set_xlabel("Cantidad")
            axs[1, 1].set_ylabel("Edad")

            plt.tight_layout()  # Ajusta todos los subgráficos
            plt.show()
            exportar(fig, "grafico_combinado.png")

        # Lista de botones con su texto y función asociada
        botones = [
            ("Gráfico de barras horizontales: Empleados - Puestos", grafico_empleado_puesto),
            ("Gráfico lineal: salario promedio por puesto", grafico_salario_puesto),
            ("Gráfico de torta: géneros", grafico_generos),
            ("Gráfico histograma: edades", grafico_edades),
            ("Gráfico combinado", grafico_combinado)
        ]
        
        # Crea y muestra cada botón en el panel principal
        for texto, accion in botones:
            tk.Button(self.panel, text=texto, command=accion,
                        bg="#666", fg="white", font=(FUENTE, 12)).pack(pady=5)

    def guardar_agenda(self):
        """
        Guarda la agenda actual en archivo JSON tras confirmación del usuario.
        """
        confirmar = messagebox.askyesno("Confirmar", "¿Desea guardar la agenda actual?")
        if confirmar:
            exito = self.guardar_empleados()    # Llama a la función que guarda en JSON
            if exito:
                messagebox.showinfo("Éxito", "Agenda guardada correctamente.")
            else:
                messagebox.showerror("Error", "No se pudo guardar la agenda.")

    def recuperar_agenda(self):
        """
        Recupera la última agenda guardada desde archivo JSON con confirmación.
        """
        confirmar = messagebox.askyesno("Confirmar", "¿Desea cargar la última agenda guardada?")
        if confirmar:
            empleados_cargados = cargar_empleados() # Intenta cargar desde archivo
            if empleados_cargados:
                self.empleados = empleados_cargados # Actualiza la lista interna
                messagebox.showinfo("Éxito", "Agenda cargada correctamente.")
                logging.info("Agenda recuperada desde archivo.")
                self.mostrar_empleados()            # Muestra los empleados cargados
            else:
                messagebox.showerror("Error", "Agenda no encontrada. No se pudo cargar los empleados.")

    def salir_app(self):
        """
        Cierra la aplicación tras confirmación del usuario.
        """
        confirmar = messagebox.askyesno("Confirmar", "¿Desea salir de la aplicación?")
        if confirmar:
            logging.info("Aplicación cerrada por el usuario.")
            self.destroy()  # Cierra la ventana principal

if __name__ == "__main__":
    # Iniciamos la aplicación
    app = Aplicacion()
    app.mainloop()          # Ejecuta el bucle principal de la interfaz 