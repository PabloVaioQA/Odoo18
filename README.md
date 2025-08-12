
# Sistema de Estacionamiento - Módulo Odoo

Este es un módulo desarrollado en Odoo 18 para gestionar el ingreso y salida de vehículos en un estacionamiento.

## 📦 Funcionalidades principales

- Registro de Clientes.
- Registro de Vehículos.
- Gestión de Lugares/Plazas de estacionamiento (libres/ocupadas).
- Ingreso de vehículos con hora de entrada y asignación de plaza.
- Salida de vehículos con cálculo automático del tiempo estacionado y total a pagar.
- Evita duplicidad de vehículos ingresados.
- Control automático del estado de las plazas (ocupado/libre).

## 🧩 Modelos principales

- `estacionamiento.cliente`: Información de cada cliente + vehiculo que le pertenece.
- `estacionamiento.vehiculo`: Información de cada vehículo.
- `estacionamiento.lugar`: Representa cada plaza de estacionamiento. Se tomo un maximo de 10 plazas.
- `estacionamiento.movimiento`: Registra Movimientos de entradas y Movimientos de salidas de vehículos.
- `estacionamiento.cobro`: Define las diferentes tarifas, ingresando la tarifa por hora, para el cálculo de pagos.

## ▶️ Uso

1. Cargar Clientes, Vehículos y Plazas en el sistema.
2. Registrar el ingreso desde el modelo `Movimientos - Entrada Vehículos`.
3. Regiustrar el retiro desde el modelo `Movimientos - Salida Vehículos`.
4. Al retirar un vehículo, marcar la salida con el botón correspondiente.
5. El sistema calculará el tiempo estacionado, el monto a pagar y liberará la plaza automáticamente.

## ⚙️ Requisitos

- Odoo 18
- Python 3.10+
- PostgreSQL (base de datos usada por Odoo)

## 📁 Instalación

1. Clonar o copiar este módulo en la carpeta `addons` de tu instancia de Odoo.
2. Reiniciar el servidor.
3. Activar el modo desarrollador.
4. Instalar el módulo `estacionamiento` desde Apps.

---

Desarrollado como proyecto educativo para práctica con el framework Odoo.
Bootcamp de programación en Odoo 18 - Hackathon organizado por UBIAR - 07/2025
👨‍💻 Desarrollado por: Pablo Vaio