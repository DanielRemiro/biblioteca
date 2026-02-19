# Módulo de Biblioteca para Odoo

Este módulo es una aplicación diseñada para gestionar una biblioteca, permitiendo la administración de libros, autores y el registro de préstamos.

## Información del Módulo
* **Nombre:** biblioteca
* **Resumen:** Ejercicio biblioteca
* **Descripción:** Aplicación para gestionar una biblioteca con modelos para libros, autores y préstamos.
* **Versión:** 0.1
* **Autor:** Daniel Remiro
* **Sitio Web:** [https://www.iespabloserrano.com](https://www.iespabloserrano.com)
* **Categoría:** odoo

## Funcionalidades Principales

### Modelos de Datos
El módulo define los siguientes modelos:
1.  **Autores (`biblioteca.autor`)**: Registra el nombre, nacionalidad y fecha de nacimiento de los autores.
2.  **Libros (`biblioteca.libro`)**: Contiene información sobre los títulos, ISBN, fecha de publicación y vinculación con un autor.
3.  **Préstamos (`biblioteca.prestamo`)**: Gestiona la salida de libros a lectores.

### Lógica de Negocio y Validaciones
* **Cálculo de Días**: El sistema calcula automáticamente los días de préstamo basándose en la fecha de préstamo y la fecha de devolución.
* **Validación de Fechas**: Existe una restricción que impide que la fecha de devolución sea anterior a la fecha de préstamo.
* **Estado de Devolución**: Incluye un campo para marcar si el libro ha sido devuelto.

### Interfaz de Usuario
* **Vistas de Lista y Formulario**: Disponibles para autores, libros y préstamos.
* **Búsqueda y Agrupación**: La vista de libros permite filtrar y agrupar por autor o por ISBN.
* **Menús**: Centralizados bajo el menú principal "Biblioteca".

## Estructura del Proyecto
* `models/`: Contiene la lógica y definición de los modelos Python.
* `views/`: Contiene los archivos XML que definen la interfaz de usuario.
* `__manifest__.py`: Archivo de configuración y declaración de dependencias.
