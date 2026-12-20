# Guía de Prácticas #01 – Estructura de Datos (UEA)
## Estudiantes : Maria Fernanda Alcivar Carrillo, Karen Antonela Chango Luna 
## Sistema de Agenda Telefónica en Python (Interfaz Gráfica)

Aplicación de escritorio con interfaz gráfica desarrollada en **Python** (`tkinter`) mediante **Visual Studio Code** para la asignatura **Estructura de Datos (Unidad I: Tipos de datos)** de la **Universidad Estatal Amazónica (UEA)**. El sistema resuelve la **Opción A (Agenda telefónica)** aplicando Programación Orientada a Objetos, tipos primitivos, conversiones de tipos, registros, vectores y matrices bidimensionales.

---
### 1. Estructura del Proyecto

```text
Practica01_AgendaTelefonica/
├── agenda.py        # Código fuente principal (clases, estructuras de datos, validaciones e interfaz gráfica)
├── contactos.txt    # Archivo de texto plano donde se almacenan y recuperan los registros persistentes
└── README.md        # Documentación técnica e instrucciones de ejecución
```

#### Persistencia de Datos en Archivo Plano (`contactos.txt`)
* El sistema incorpora escritura y lectura automática mediante archivos de texto plano (`contactos.txt`) delimitados por el carácter `|`.
* Cada vez que se registra un nuevo contacto, el programa lo almacena en el vector en memoria y actualiza el archivo `contactos.txt`.
* Al cerrar y volver a ejecutar la aplicación, el sistema lee automáticamente `contactos.txt`, reconstruye los objetos `Contacto` en el vector unidimensional y recalcula la matriz bidimensional de 3 × 2 sin pérdida de información.

---

### 2. Arquitectura y Elementos Implementados (Según Guía UEA)

#### Programación Orientada a Objetos (POO)
El sistema está estructurado en **tres clases principales** con atributos privados encapsulados (`__`) y métodos de acceso (*getters*):
* **`Contacto`:** Modela cada registro individual del sistema y protege la integridad de sus atributos.
* **`AgendaTelefonica`:** Administra el vector de almacenamiento, las consultas por criterio y el cálculo estadístico de la matriz de resumen.
* **`InterfazAgendaApp`:** Gestiona la interfaz gráfica de usuario (`tkinter`), los eventos de los botones, las ventanas emergentes de validación y la visualización tabular.

#### Tipos de Datos y Conversiones
* **Texto (`str`):** Nombres completos, número telefónico (validado numéricamente para conservar ceros iniciales) y correo electrónico.
* **Carácter (`char` / `str` de longitud 1):** Código de categoría (`'F'` para Familia, `'T'` para Trabajo, `'O'` para Otro).
* **Entero (`int`):** Edad del contacto, obtenida mediante conversión explícita con `int()`.
* **Real (`float`):** Saldo promedio de recarga o plan mensual, obtenido mediante conversión explícita con `float()`.
* **Lógico (`bool`):** Condición de contacto favorito (`True` / `False`).

#### Estructuras de Datos de la Unidad I
* **Registros / Objetos:** Instancias de la clase `Contacto` que agrupan datos heterogéneos de una misma persona.
* **Vector unidimensional (`__vector_contactos`):** Arreglo de capacidad fija (`[None] * capacidad_maxima`) que almacena secuencialmente los contactos sin emplear colecciones externas no permitidas.
* **Matriz bidimensional (`__matriz_resumen` de 3 × 2):** Estructura tabular donde las **3 filas** representan las categorías (`Familia`, `Trabajo`, `Otro`) y las **2 columnas** contabilizan la condición de favorito (`Sí`, `No`).

---

### 3. Requisitos Previos
* Tener instalado **Python 3.10 o superior** (incluye la librería gráfica `tkinter` de forma nativa).
* Editor de código como **Visual Studio Code**.

---

### 4. Cómo Ejecutar la Aplicación Paso a Paso

1. **Descargar o clonar el repositorio** en tu computadora:
   ```bash
   git clone https://github.com
   ```
2. **Abrir el proyecto en Visual Studio Code:**
   * Abre **Visual Studio Code**.
   * Ve a **Archivo (File) > Abrir carpeta (Open Folder)** y selecciona la carpeta del proyecto.
3. **Ejecutar el programa:**
   * Abre el archivo `agenda.py` y haz clic en el botón **Run ▶** (esquina superior derecha), o abre la terminal (`Ctrl + Ñ`) y ejecuta:
     ```bash
     python agenda.py
     ```
     *(Si en tu sistema no reconoce `python`, usa `py agenda.py` o `python3 agenda.py`).*

---
---

### 5. Declaración de Uso de Inteligencia Artificial

* **Modalidad de desarrollo:** Desarrollo manual convencional en **Visual Studio Code** (sin el uso de extensiones de agentes de IA integrados dentro del editor).
* **Herramienta de apoyo utilizada:** **Gemini (Google)** mediante interfaz web conversacional.
* **Propósito y alcance:** Se empleó únicamente como guía de consulta para estructurar la Programación Orientada a Objetos (`Contacto`, `AgendaTelefonica` e `InterfazAgendaApp`), diseñar la interfaz gráfica en `tkinter` y validar el manejo de excepciones (`try-except`).
* **Verificación:** Todo el código fue implementado, probado y verificado manualmente por las  estudiante mediante ejecuciones reales en Visual Studio Code.

### 6. Funcionalidades de la Interfaz Gráfica

Al iniciar la aplicación se abre una ventana interactiva con las 5 acciones solicitadas en la guía, protegidas mediante bloques `try-except` y alertas visuales:

1. **Registrar Contacto (`✚ Registrar Contacto`):** Valida los campos ingresados y almacena el objeto `Contacto` en el vector.
2. **Visualizar Todos (`📋 Visualizar Todos`):** Despliega en la tabla principal todos los registros almacenados en el vector.
3. **Consultar (`🔍 Consultar`):** Filtra y muestra los contactos que coincidan con el nombre o categoría (`Familia`, `Trabajo`, `Otro`) escritos en la barra de búsqueda.
4. **Reporte Matriz 3x2 (`📊 Reporte Matriz 3x2`):** Abre una ventana emergente con la tabla cruzada de totales por categoría y condición de favorito.
5. **Salir (`✖ Salir`):** Cierra la aplicación de forma segura.
