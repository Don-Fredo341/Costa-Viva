# ADR-002: Usuario personalizado con login por correo

- **Estado:** Aceptada
- **Fecha:** 2026-11-28

## Contexto

En Django, la estructura del modelo de usuario define la tabla principal sobre la que se construyen todas las relaciones de autenticación, permisos y el historial de migraciones del proyecto. Esta decisión se tomó antes de ejecutar el primer `migrate`, ya que una vez creadas las tablas iniciales en la base de datos, modificar la clave foránea de usuario en el árbol de migraciones resulta altamente complejo y propenso a errores. Para la tienda en línea Costa Viva, los clientes necesitan un acceso rápido y familiar sin tener que recordar un nombre de usuario adicional.

## Decisión

- Implementar un **modelo `User` propio** heredando de `AbstractUser` dentro de la app `accounts` y registrarlo mediante `AUTH_USER_MODEL`.
- Eliminar el campo de nombre de usuario estableciendo `username = None` para simplificar el registro y evitar datos redundantes.
- Configurar el **correo electrónico (`email`) como identificador principal** de inicio de sesión mediante `USERNAME_FIELD = "email"` y exigir unicidad con `unique=True`.
- Desarrollar un **`UserManager` personalizado** que gestione la creación de usuarios y superusuarios utilizando el correo electrónico en lugar del `username`.

## Alternativas descartadas

- **Usuario por defecto de Django (`auth.User`):** exige obligatoriamente un `username` único, no marca el `email` como único de forma nativa y dificulta añadir campos propios del negocio. Además, empezar con el usuario por defecto y migrar a uno propio después del primer `migrate` resulta peligroso para la integridad de la base de datos.
- **Modelo personalizado manteniendo `username`:** añade fricción innecesaria en el formulario de registro y obliga a los compradores a recordar un alias que no aporta valor al proceso de compra.
- **Perfil en una tabla aparte (`OneToOneField`):** aunque permite extender datos, no resuelve la autenticación nativa por correo electrónico y obliga a realizar consultas adicionales (`JOIN`) cada vez que se accede a la información básica del usuario.

## Consecuencias

- **Positivas:** experiencia de registro e inicio de sesión más limpia para los clientes, control total desde el día uno sobre los atributos del usuario, integridad garantizada a nivel de base de datos mediante `unique=True` y compatibilidad nativa con el sistema de permisos y el panel administrativo de Django.

- **Negativas:** cambiar esta arquitectura en etapas posteriores del desarrollo requeriría reconstruir la base de datos o reescribir el historial de migraciones. Es obligatorio implementar y mantener un `UserManager` propio, y como el correo funciona como identificador principal, permitir que un usuario cambie su correo electrónico implicará implementar reglas estrictas de verificación.