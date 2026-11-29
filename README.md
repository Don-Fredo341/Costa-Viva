# Costa Viva

![CI](https://github.com/Don-Fredo341/Costa-Viva/actions/workflows/ci.yml/badge.svg)

Tienda web para un negocio familiar de Manabí, Ecuador: café de altura,
chocolate artesanal, artesanías de paja toquilla y cuidado personal.
Permite ver productos, armar un carrito, pagar con tarjeta y controlar
el inventario para no vender lo que no existe.

> **Estado:** Sprint 0 completado (cimientos). Catálogo, carrito y pagos
> están planificados en los siguientes sprints.

## Demo

Próximamente (se publicará en el Sprint 8).

## Stack

- Python 3.12, Django 5.2, PostgreSQL 16
- Docker y Docker Compose
- pytest y pytest-django (pruebas)
- ruff y pre-commit (calidad de código)
- GitHub Actions (integración continua)

## Cómo levantar el proyecto

Requisitos: Git, Docker Desktop.

```bash
# 1. Clonar el repositorio
git clone https://github.com/Don-Fredo341/Costa-Viva.git
cd Costa-Viva

# 2. Crear tu archivo de variables de entorno
cp .env.example .env
# Edita .env y cambia DJANGO_SECRET_KEY y POSTGRES_PASSWORD
# (sin espacios al final de cada línea)

# 3. Levantar todo
docker compose up --build

# 4. En otra terminal: crear las tablas y un administrador
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py createsuperuser
```

Abre http://localhost:8000 (no uses 0.0.0.0).
El panel de administración está en http://localhost:8000/admin.

## Pruebas y calidad

```bash
docker compose run --rm web pytest
docker compose run --rm web ruff check .
docker compose run --rm web ruff format --check .
```

## Usuarios de prueba

Aún no hay datos de ejemplo. Se agregará un comando `seed` en el Sprint 1.
Mientras tanto, crea tu propio administrador con `createsuperuser`.

## API (Swagger)

Próximamente (Sprint 6).

## Base de datos

Ver el diagrama en [docs/04-modelo-de-datos.md](docs/04-modelo-de-datos.md).

## Documentación

- [Visión y alcance](docs/01-vision-y-alcance.md)
- [ADR-001: Monolito modular](docs/adr/001-monolito-modular.md)
- [ADR-002: Usuario personalizado](docs/adr/002-usuario-personalizado.md)
- [Guía de contribución](CONTRIBUTING.md)

## Licencia

MIT