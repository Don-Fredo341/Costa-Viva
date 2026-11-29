# Sprint 0: Cimientos

- **Fechas:** 2026-10-19 a 2026-11-29
- **Estado:** Completado

## Objetivo

Dejar listo el esqueleto del proyecto: repositorio, entorno con Docker y
PostgreSQL, configuración por entorno, usuario personalizado, calidad de
código automática y CI en verde.

## Lo hecho

- Repositorio con `.gitignore`, `.env.example` y estructura de `docs/`.
- Docker Compose con Django y PostgreSQL 16 (con healthcheck y volumen).
- Settings separados en `base`, `dev` y `prod`, leyendo variables de entorno.
- Usuario personalizado con login por correo, creado antes del primer `migrate`.
- ruff y pre-commit; prueba de humo con pytest.
- CI en GitHub Actions (lint, formato y pruebas con PostgreSQL).
- ADR-001, ADR-002, diagrama de base de datos v1 y README con badge del CI.

## Definición de terminado

- [x] `docker compose up` muestra la página de inicio.
- [x] El CI está en verde.

## Lo aprendido

- **Ramas locales vs. remotas:** La rama local reside en el entorno de trabajo individual para desarrollar y confirmar *commits* de forma aislada; la rama remota se aloja en el servidor (GitHub) como repositorio centralizado de respaldo e integración, sincronizándose mediante `git push` y `git pull`.
- **Exclusión del archivo `.env`:** Almacena credenciales, llaves de cifrado y parámetros sensibles de entorno. Se excluye mediante `.gitignore` para prevenir brechas de seguridad en el control de versiones, versionando únicamente una plantilla `.env.example` sin valores reales.
- **Funcionamiento de los *hooks* de `pre-commit`:** Automatizan auditorías de calidad (formato, *linters* y reglas de estilo) antes de consolidar un *commit*, bloqueando la operación si el código incumple los estándares definidos.
- **Definición del modelo `User` previo al primer `migrate`:** Django acopla las claves foráneas de autenticación, permisos y el historial de migraciones al modelo inicial. Alterar `AUTH_USER_MODEL` tras ejecutar las migraciones iniciales compromete la integridad referencial del esquema relacional.
- **Resolución de incidencias de entorno (WSL/Docker y BIOS):** El error `ERROR_BAD_EXE_FORMAT` en Docker Desktop se resolvió reinstalando limpiamente el subsistema WSL vía PowerShell (`wsl --install --web-download`). Por su parte, la pérdida recurrente de configuración del firmware UEFI/BIOS se corrigió reemplazando la batería CMOS (CR2032) agotada y restableciendo los parámetros del reloj del sistema.
## Pendiente para el Sprint 1

- ADR-003 (control de stock).
- Catálogo, búsqueda, filtros y comando `seed`.