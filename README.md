# Gestión de Nómina - Constructora Mejor

## Descripción del Proyecto

El presente proyecto consiste en el desarrollo de una aplicación para gestionar los datos básicos del pago de nómina de los empleados de la empresa **Constructora Mejor**, elaborado como parte de la **Fase 2 - Abstracción y Diseño** del curso 301305_80.

El programa, que cuenta con una interfaz gráfica amigable, permite registrar información de los empleados, utilizar clases (Programación Orientada a Objetos) y calcular el valor a pagar por concepto de nómina dependiendo del cargo que se desempeña y los días laborados.

## Información Académica

- **Curso:** 301305_80
- **Fase:** Fase 2 - Abstracción y Diseño
- **Tutor:** Fidias Rafael Barros Montes
- **Estudiante:** Cristian Andrés Castro Rojas

## Objetivo

Desarrollar una solución de software en Python con interfaz gráfica (GUI) que permita modelar la gestión de datos básicos de nómina, aplicando conceptos fundamentales de abstracción y diseño orientado a clases (POO).

## Funcionalidades

- **Validación de seguridad básica:** Control de acceso a la aplicación mediante validación de contraseña genérica y campo enmascarado.
- **Interfaz gráfica amigable (GUI):** Ventanas con un diseño visual estructurado e interactivo usando librería estándar.
- **Solicitud y validación de datos del empleado:**
  - Identificación (solo numérica de 10 dígitos)
  - Nombre completo
  - Género (Masculino/Femenino)
  - Cargo Laboral en lista desplegable
  - Días laborados (1-31)
- **Automatización de campos:** Generación automática de fecha/hora y configuración automática del "Valor del día" bloqueado contra edición.
- **Cálculo de Nómina:** Utilización de las clases y métodos para calcular el valor neto a pagar basado en el salario por día correspondiente al cargo.
- **Presentación de resultados (Reporte):** Resumen detallado que muestra la información completa del empleado y el monto total final de nómina.

## Requisitos del Sistema

- Python 3.10 o superior (incluye librería estándar de `tkinter`).
- Editor de código compatible con Python (Visual Studio Code u otro IDE).
- _No requiere instalación de dependencias ni librerías externas mediante pip._

## Instalación y Ejecución

1. Descargar o clonar el repositorio.
2. Ubicarse en la carpeta principal del proyecto (`Gestion de Nomina`).
3. Ejecutar el archivo principal desde la terminal:
   ```bash
   python main.py
   ```

## Derechos de Autor

El contenido de este repositorio es de uso estrictamente académico.

**Se prohíbe:**

- Copiar total o parcialmente el contenido.
- Distribuir o modificar el material.
- Presentarlo como trabajo propio sin autorización del autor.

Cualquier uso indebido de este material puede constituir una falta a la ética académica.
