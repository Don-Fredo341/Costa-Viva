# ADR-001: Monolito modular con Docker Compose

- **Estado:** Aceptada
- **Fecha:** 2026-11-28

## Contexto

Costa Viva es un negocio familiar que hoy vende por WhatsApp e Instagram.
Necesita una tienda en línea con catálogo, carrito, pagos con tarjeta e
inventario confiable. El proyecto lo desarrolla una sola persona, con
presupuesto limitado (hosting gratuito o muy barato).

## Decisión

- Construir **un monolito modular** con Django: una sola aplicación
  desplegable, dividida en apps con responsabilidades claras
  (accounts, catalog, cart, orders, payments).
- Usar **Docker Compose**: un servicio `web` (Django) y un servicio `db`
  (PostgreSQL 16), levantados con `docker compose up`.
- Usar **psycopg 3** como driver de PostgreSQL, porque es el driver
  moderno y soportado oficialmente por Django.
- Separar la configuración en `base`, `dev` y `prod`, leyendo los
  secretos desde variables de entorno.

## Alternativas descartadas

- **Microservicios:** exigen varios despliegues y comunicación entre
  servicios. Una sola persona no puede mantenerlos, y el acta los deja
  fuera de alcance.
- **Instalar Python y PostgreSQL directo en Windows, sin Docker:** cada
  computador queda distinto ("en mi máquina funciona"). Docker garantiza
  el mismo entorno para todos (RNF-04).
- **SQLite:** es simple, pero no soporta bien el bloqueo de filas
  (`select_for_update`) que necesitamos para proteger el stock.

## Consecuencias

- **Positivas:** despliegue simple, un solo repositorio, transacciones
  atómicas entre carrito, pedidos y stock, entorno reproducible.
- **Negativas:** toda la app comparte una base de datos y escala junta;
  si una parte crece mucho, habrá que separarla. Hay que mantener la
  disciplina de no mezclar las apps entre sí.