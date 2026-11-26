# Resultados de pruebas funcionales

## 1. Objetivo

Verificar el correcto funcionamiento de la API REST desarrollada para centralizar las novedades de inventario de las tiendas, comprobando el registro, consulta, validación y persistencia de las solicitudes.

## 2. Metodología

Se realizaron pruebas funcionales manuales mediante Swagger UI, herramienta de documentación interactiva proporcionada por FastAPI.

Se utilizaron datos ficticios y se evaluaron escenarios exitosos y de error, comparando los resultados esperados con las respuestas obtenidas por la API.

## 3. Entorno de pruebas

- Sistema operativo: Windows 11.
- Lenguaje: Python.
- Framework: FastAPI.
- Base de datos: SQLite.
- Herramienta de pruebas: Swagger UI.
- Entorno de ejecución: local.
- Fecha de ejecución: 26 de noviembre de 2026.

## 4. Casos de prueba

| ID | Escenario | Resultado esperado | Resultado observado | Estado |
|---|---|---|---|---|
| CP-01 | Registrar una solicitud válida. | HTTP 201. Registro exitoso con fecha de creación automática. | HTTP 201. La solicitud se registró correctamente y se generó la fecha de creación. | Aprobado |
| CP-02 | Registrar una solicitud con un identificador existente. | HTTP 409. Mensaje de identificador duplicado. | HTTP 409. La API rechazó el registro duplicado y devolvió el mensaje correspondiente. | Aprobado |
| CP-03 | Registrar una solicitud con prioridad inválida. | HTTP 422. Error de validación. | HTTP 422. La API rechazó el valor de prioridad no permitido. | Aprobado |
| CP-04 | Registrar una solicitud sin descripción. | HTTP 422. Error por campo obligatorio faltante. | HTTP 422. La API identificó la ausencia del campo obligatorio e impidió el registro. | Aprobado |
| CP-05 | Consultar todas las solicitudes. | HTTP 200. Listado de registros almacenados. | HTTP 200. Se recuperaron correctamente las solicitudes almacenadas. | Aprobado |
| CP-06 | Consultar solicitudes filtrando por estado y prioridad. | HTTP 200. Únicamente los registros que cumplen ambos filtros. | HTTP 200. Se obtuvieron únicamente las solicitudes que coincidían con los filtros establecidos. | Aprobado |
| CP-07 | Reiniciar la aplicación y consultar las solicitudes. | Los registros permanecen almacenados en SQLite. | Después de reiniciar la aplicación, las solicitudes continuaron disponibles para su consulta. | Aprobado |

## 5. Resumen de resultados

- Total de casos ejecutados: 7.
- Casos aprobados: 7.
- Casos fallidos: 0.
- Porcentaje de cumplimiento de las pruebas ejecutadas: 100 %.

## 6. Conclusión

Los resultados obtenidos permiten confirmar el correcto funcionamiento de las funcionalidades evaluadas, incluyendo el registro y consulta de solicitudes, la aplicación de filtros, la validación de datos, la prevención de identificadores duplicados y la persistencia de la información.

Se decidió realizar pruebas manuales mediante Swagger UI debido al alcance reducido del prototipo y al tiempo disponible para el desarrollo.

Como mejora para una siguiente versión, se propone incorporar pruebas automatizadas mediante Pytest para facilitar la detección de regresiones y garantizar que futuras modificaciones no afecten las funcionalidades existentes.