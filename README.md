# Sistema de Gestión de Empleados en Python

Este proyecto permite gestionar empleados mediante una interfaz visual. Incluye funciones CRUD, generación automática, gráficos con matplotlib, y almacenamiento en JSON.

---

# 🖥️ Requisitos del sistema

- Sistema operativo: Windows 10 o superior
- Resolución recomendada: 1280x720 o más (para que la interfaz se vea bien)
- No requiere conexión a internet

******* INSTALACIÓN *******

# 🐍 Python
Versión recomendada: Python 3.10 o superior

# Verificá con:

python --version

# 📦 Librerías necesarias
El sistema usa solo una librería externa: matplotlib. Todo lo demás es estándar en Python (tkinter, json, random, logging, etc.).

*** Instalación recomendada ***

1. Crear entorno virtual (opcional pero recomendado):

python -m venv venv

2. Activar entorno virtual:

# En PowerShell
venv\Scripts\Activate.ps1

# En CMD
venv\Scripts\activate.bat

3. Instalar matplotlib (versión compatible):

pip install matplotlib==3.9.2

Esta versión evita problemas de compilación en Windows y funciona bien con Python 3.10.


# 🧪 Verificación
Después de instalar, podés probar que todo está listo con:

python -c "import matplotlib.pyplot as plt; print('Matplotlib OK')"


# 🚀 Ejecución
Finalizada la instalación ejecutar con:

python gestion_empleados.py
