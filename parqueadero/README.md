# Sistema de Gestión de Parqueadero

## Descripción
Aplicación web desarrollada en Django para la gestión de parqueaderos. Permite administrar clientes, vehículos, espacios, tarifas, entradas y salidas, además de generar reportes y manejar control de acceso por roles.

## Tecnologías utilizadas
- Python
- Django
- SQLite
- HTML
- CSS

## Funcionalidades principales
- Gestión de clientes
- Gestión de vehículos
- Gestión de espacios
- Registro de entrada y salida
- Cálculo automático de tarifas
- Generación de comprobante de salida
- Reportes de ingresos
- Filtros de búsqueda
- Sistema de login y logout
- Control de acceso por roles (Administrador y Operador)

## Roles del sistema
### Administrador
- Acceso total al sistema
- Configuración de usuarios y roles
- Gestión de tarifas y reportes

### Operador
- Registro de entradas y salidas
- Consulta de información
- Sin acceso a configuración

## Instalación y ejecución

1. Crear entorno virtual:
```bash
python -m venv .venv
