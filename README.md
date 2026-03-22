# 🎮 Sistema de Registro de Visitantes – Tienda de Videojuegos

## 📌 Descripción

Este proyecto consiste en una aplicación de escritorio desarrollada en Python utilizando Tkinter, que permite gestionar el registro de visitantes en una tienda de videojuegos.

El sistema implementa operaciones CRUD (Crear, Leer, Eliminar) y está estructurado bajo una arquitectura modular por capas, separando claramente la lógica del negocio, los datos y la interfaz gráfica.

---

## 🎯 Objetivo

Desarrollar una aplicación que permita:

* Registrar visitantes
* Visualizar registros en una tabla dinámica
* Eliminar visitantes
* Limpiar formularios

Aplicando buenas prácticas como:

* Programación Orientada a Objetos (POO)
* Encapsulamiento
* Separación de responsabilidades
* Inyección de dependencias

---

## 🧩 Estructura del Proyecto

```
visitas_app/
│
├── main.py                # Punto de entrada
├── modelos/
│   └── visitante.py       # Clase Visitante
├── servicios/
│   └── visita_servicio.py # Lógica del sistema (CRUD)
└── ui/
    └── app_tkinter.py     # Interfaz gráfica
```

---

## ⚙️ Tecnologías Utilizadas

* Python 3
* Tkinter (librería estándar)
* ttk (para la tabla Treeview)

---

## 🚀 Funcionalidades

### ✔ Registrar visitante

Permite ingresar:

* Cédula
* Nombre completo
* Motivo de visita

### ✔ Visualizar visitantes

Los datos se muestran en una tabla dinámica (Treeview).

### ✔ Eliminar visitante

Permite eliminar un registro seleccionado.

### ✔ Validaciones

* Campos obligatorios
* Evita duplicados por cédula
* Mensajes de error y confirmación

---

## ▶️ Ejecución del Proyecto

1. Clonar o descargar el proyecto
2. Ubicarse en la carpeta raíz
3. Ejecutar:

```
python main.py
```

---

## 🧠 Arquitectura del Sistema

El proyecto sigue una arquitectura por capas:

* **Modelo:** Define la estructura del visitante
* **Servicio:** Maneja la lógica y almacenamiento
* **UI:** Interfaz gráfica y eventos
* **Main:** Punto de inicio

Esto permite:

* Mejor mantenimiento
* Código organizado
* Separación de responsabilidades

---

## 🔐 Principios Aplicados

* Encapsulamiento (lista privada en el servicio)
* Inyección de dependencias (UI recibe el servicio)
* Modularidad
* Reutilización de código

---

## 📈 Posibles Mejoras

* Implementar edición de registros (UPDATE)
* Guardar datos en archivo o base de datos
* Mejorar diseño visual
* Agregar búsqueda de visitantes

---

## 👨‍💻 Autor

Juan Pérez

---

## 📚 Conclusión

El sistema cumple con los requisitos establecidos, implementando correctamente un CRUD en una arquitectura modular, demostrando el uso de POO y el manejo de interfaces gráficas en Python.

---
