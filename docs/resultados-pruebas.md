# API REST - Novedades de Inventario

## 1. Descripción del proyecto

Prototipo desarrollado como parte de la prueba técnica para el cargo de Analista de Desarrollo Tecnológico de Vélez.

La solución busca centralizar las novedades de inventario reportadas por las tiendas, permitiendo registrar solicitudes, identificar su prioridad y consultar la información mediante filtros por estado y prioridad.

Se desarrolló una API REST sencilla y modular, priorizando la facilidad de instalación, mantenimiento y comprensión del código.

## 2. Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python | Lenguaje de programación. |
| FastAPI | Desarrollo de los endpoints REST. |
| Pydantic | Modelado y validación de datos. |
| SQLite | Persistencia de información. |
| Uvicorn | Servidor de ejecución de la API. |
| Swagger UI | Documentación interactiva y pruebas funcionales. |
| Git y GitHub | Control de versiones y gestión del código fuente. |

## 3. Funcionalidades

- Registro de solicitudes de novedades de inventario.
- Consulta de solicitudes almacenadas.
- Filtrado por estado y prioridad, individual o combinado.
- Validación de campos obligatorios y valores permitidos.
- Prevención de registros duplicados por identificador.
- Generación automática de la fecha de creación.
- Persistencia de información mediante SQLite.
- Manejo de errores mediante códigos de respuesta HTTP.

## 4. Estructura del proyecto

| Archivo | Responsabilidad |
|---|---|
| app/main.py | Inicialización y configuración de la aplicación. |
| app/database.py | Conexión e inicialización de SQLite. |
| app/schemas.py | Modelos de datos y reglas de validación. |
| app/repository.py | Operaciones de almacenamiento y consulta. |
| app/routes.py | Definición de endpoints y respuestas HTTP. |
| docs/resultados-pruebas.md | Documentación de las pruebas funcionales. |
| requirements.txt | Dependencias del proyecto. |
| .gitignore | Exclusión de archivos locales y temporales. |
| README.md | Documentación general del proyecto. |

Esta estructura permite separar las responsabilidades de la aplicación sin incorporar capas adicionales innecesarias para el alcance del prototipo.

## 5. Instalación y ejecución

### Requisitos previos

- Python 3.10 o superior, compatible con las versiones de las dependencias.
- Git, en caso de clonar el repositorio.
- Terminal de comandos.

### Paso 1. Obtener el proyecto

Clonar o descargar el repositorio de GitHub y abrir una terminal ubicada en la carpeta raíz del proyecto.

### Paso 2. Crear el entorno virtual

```powershell
python -m venv .venv
```

### Paso 3. Activar el entorno virtual

En Windows, utilizando PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### Paso 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### Paso 5. Ejecutar la aplicación

```bash
python -m uvicorn app.main:app --reload
```

El servidor estará disponible en:

http://127.0.0.1:8000

La documentación interactiva estará disponible en:

http://127.0.0.1:8000/docs

La base de datos SQLite se genera automáticamente durante el inicio de la aplicación, por lo que no es necesario realizar configuraciones adicionales.

## 6. Endpoints disponibles

### POST /solicitudes

Permite registrar una nueva solicitud de novedad de inventario.

Ejemplo del cuerpo de la petición:

```json
{
  "id": 101,
  "tienda": "Santafé",
  "tipo": "Diferencia de inventario",
  "descripcion": "Faltan 5 unidades",
  "prioridad": "Alta",
  "estado": "Pendiente"
}
```

La fecha de creación se genera automáticamente en el servidor y se incluye en la respuesta.

| Código HTTP | Descripción |
|---|---|
| 201 | Solicitud registrada correctamente. |
| 409 | El identificador ya existe. |
| 422 | Los datos enviados no cumplen las validaciones. |

### GET /solicitudes

Permite consultar las solicitudes almacenadas, con filtros opcionales por estado y prioridad.

| Petición | Descripción |
|---|---|
| GET /solicitudes | Consulta todas las solicitudes. |
| GET /solicitudes?estado=Pendiente | Filtra por estado. |
| GET /solicitudes?prioridad=Alta | Filtra por prioridad. |
| GET /solicitudes?estado=Pendiente&prioridad=Alta | Aplica ambos filtros. |

| Código HTTP | Descripción |
|---|---|
| 200 | Consulta realizada correctamente. |
| 422 | Los filtros contienen valores no permitidos. |

Si no existen solicitudes que coincidan con los filtros, se devuelve una lista vacía.

## 7. Supuestos y reglas de negocio

Debido a que el enunciado no establece un catálogo completo de valores, se adoptaron los siguientes supuestos:

- El identificador debe ser un número entero positivo, único y proporcionado por el cliente.
- Todos los campos definidos en el modelo de entrada son obligatorios.
- Los campos de tienda, tipo y descripción no pueden estar vacíos.
- Las prioridades permitidas son Baja, Media y Alta.
- Los estados permitidos son Pendiente, En proceso y Resuelta.
- El tipo de novedad se maneja como texto libre.
- La tienda se registra como texto, sin consultar un catálogo externo en esta versión.
- La fecha de creación se genera automáticamente en UTC.
- Los filtros de estado y prioridad pueden utilizarse individualmente o de manera combinada.

## 8. Pruebas funcionales

Se realizaron siete casos de prueba manuales mediante Swagger UI, utilizando datos ficticios y evaluando escenarios exitosos y de error.

| ID | Caso de prueba | Resultado |
|---|---|---|
| CP-01 | Registro de solicitud válida. | Aprobado |
| CP-02 | Registro con identificador duplicado. | Aprobado |
| CP-03 | Registro con prioridad inválida. | Aprobado |
| CP-04 | Registro sin un campo obligatorio. | Aprobado |
| CP-05 | Consulta general de solicitudes. | Aprobado |
| CP-06 | Consulta con filtros combinados. | Aprobado |
| CP-07 | Persistencia después de reiniciar la aplicación. | Aprobado |

**Resultado general:** 7 casos ejecutados, 7 aprobados y 0 fallidos.

### Cómo reproducir las pruebas

1. Iniciar la aplicación.
2. Acceder a Swagger UI mediante la ruta /docs.
3. Seleccionar el endpoint correspondiente.
4. Presionar Try it out.
5. Ingresar los datos y ejecutar la petición.
6. Comparar el código HTTP y la respuesta obtenida con el resultado esperado.

Para las pruebas de registro exitoso se debe utilizar un identificador que no exista previamente en la base de datos.

Los resultados esperados y observados se encuentran documentados en [Resultados de pruebas funcionales](docs/resultados-pruebas.md).

## 9. Decisiones técnicas

### Elección de FastAPI

Se seleccionó FastAPI por su facilidad para desarrollar servicios REST, su integración con Pydantic y la generación automática de documentación interactiva, permitiendo reducir el tiempo de desarrollo y facilitar la validación de los endpoints.

### Elección de SQLite

Se utilizó SQLite como mecanismo de persistencia debido a que permite conservar la información después de reiniciar la aplicación, sin requerir la instalación ni configuración de un servidor de bases de datos.

Adicionalmente, permite garantizar la unicidad de los identificadores mediante una clave primaria.

### Decisión técnica descartada

Se descartó el almacenamiento exclusivamente en memoria porque implicaría perder las solicitudes registradas cada vez que se reinicie la aplicación.

Aunque esta alternativa era más sencilla de implementar, SQLite ofrece persistencia con un bajo nivel de complejidad adicional.

### Estrategia de pruebas

Inicialmente se contempló incorporar pruebas automatizadas mediante Pytest. Sin embargo, considerando el alcance del prototipo, el tiempo disponible y los requerimientos del reto, se optó por realizar y documentar pruebas manuales mediante Swagger UI.

Esta decisión permitió reducir las dependencias del proyecto y concentrar el esfuerzo en verificar las funcionalidades solicitadas.

## 10. Consideraciones de seguridad y mantenimiento

- Se utilizan consultas SQL parametrizadas para prevenir inyecciones SQL.
- La validación de datos se realiza antes de ejecutar las operaciones de almacenamiento.
- La clave primaria de SQLite evita identificadores duplicados.
- Las dependencias directas se encuentran declaradas en requirements.txt.
- El entorno virtual, las bases de datos locales y los archivos temporales se excluyen del control de versiones.
- Las pruebas se realizaron utilizando información ficticia.

El prototipo está destinado a una ejecución local y no cuenta con mecanismos de autenticación ni autorización, por lo que no se recomienda exponerlo directamente en un entorno de producción.

## 11. Limitaciones y mejoras futuras

La principal limitación del prototipo es que actualmente no permite actualizar el estado de una solicitud después de su registro.

En una siguiente versión se incorporaría un endpoint PATCH que permita gestionar el ciclo de vida de las solicitudes.

Otras posibles mejoras son:

- Incorporar pruebas automatizadas.
- Implementar autenticación y autorización.
- Integrar notificaciones automáticas para solicitudes de prioridad alta.
- Validar las tiendas mediante una API externa de catálogo.
- Incorporar paginación en las consultas.
- Evaluar una base de datos como PostgreSQL ante un aumento del volumen de información y la concurrencia.

## 12. Uso de inteligencia artificial

Durante el desarrollo del reto se utilizó ChatGPT como herramienta de apoyo técnico para la consulta de comandos, aclaración de conceptos, revisión de alternativas de implementación, propuestas de código y resolución de dudas puntuales.

También se utilizó como apoyo para la representación gráfica de la propuesta de automatización, a partir de los criterios y decisiones técnicas planteados durante su diseño.

Adicionalmente, se contó con su asistencia para estructurar y redactar el presente README, con el propósito de comunicar de manera clara, organizada y precisa la información técnica del proyecto.

Las sugerencias recibidas fueron evaluadas de acuerdo con los requerimientos y el alcance del prototipo. El funcionamiento de la solución fue verificado mediante pruebas realizadas en el entorno local.

Las interacciones más relevantes, las decisiones adoptadas y los mecanismos de verificación se encuentran registrados en la bitácora de inteligencia artificial.