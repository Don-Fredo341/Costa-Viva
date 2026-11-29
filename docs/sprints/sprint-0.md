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

(Escribe aquí 3 a 5 puntos con tus palabras. Ideas: diferencia entre
rama local y remota, por qué `.env` no se sube, qué hace un hook de
pre-commit, por qué el usuario personalizado va antes del primer migrate,
qué problemas tuviste con Docker o el BIOS y cómo los resolviste.)

## Pendiente para el Sprint 1

- ADR-003 (control de stock).
- Catálogo, búsqueda, filtros y comando `seed`.