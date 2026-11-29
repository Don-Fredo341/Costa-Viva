# Modelo de datos (v1)

Diagrama entidad-relación del proyecto Costa Viva.

- **Implementado (Sprint 0):** `User`.
- **Planificado (Sprints 1 a 5):** el resto. Puede cambiar al implementarse.

```mermaid
erDiagram
    %% Una persona tiene varias direcciones (RF-02)
    USER ||--o{ ADDRESS : tiene
    %% Una categoría agrupa varios productos (RF-04)
    CATEGORY ||--o{ PRODUCT : contiene
    %% Un producto tiene varias imágenes (RF-04)
    PRODUCT ||--o{ PRODUCT_IMAGE : tiene
    %% Un usuario tiene un carrito con varios ítems (RF-09)
    USER ||--o| CART : posee
    CART ||--o{ CART_ITEM : contiene
    PRODUCT ||--o{ CART_ITEM : "se agrega en"
    %% Un usuario hace pedidos; cada pedido tiene varios ítems (RF-12, RF-16)
    USER ||--o{ ORDER : realiza
    ORDER ||--o{ ORDER_ITEM : contiene
    PRODUCT ||--o{ ORDER_ITEM : "origen de"
    %% Un pedido tiene pagos (RF-13)
    ORDER ||--o{ PAYMENT : "se paga con"

    USER {
        bigint id PK
        string email UK "login, único"
        string password "hash"
        string first_name
        string last_name
        string phone
        bool is_staff
        bool is_active
    }
    ADDRESS {
        bigint id PK
        bigint user_id FK
        string line1
        string city
        string province
    }
    CATEGORY {
        bigint id PK
        string name
        string slug UK
    }
    PRODUCT {
        bigint id PK
        bigint category_id FK
        string name
        text description
        decimal price "Decimal, nunca float"
        int stock "protegido con select_for_update"
    }
    PRODUCT_IMAGE {
        bigint id PK
        bigint product_id FK
        string image
    }
    CART {
        bigint id PK
        bigint user_id FK
    }
    CART_ITEM {
        bigint id PK
        bigint cart_id FK
        bigint product_id FK
        int quantity
    }
    ORDER {
        bigint id PK
        bigint user_id FK
        string status "pendiente, pagado, enviado, entregado, cancelado"
        decimal total
        datetime created_at
    }
    ORDER_ITEM {
        bigint id PK
        bigint order_id FK
        bigint product_id FK
        string product_name "copia al comprar (RF-16)"
        decimal unit_price "copia al comprar (RF-16)"
        int quantity
    }
    PAYMENT {
        bigint id PK
        bigint order_id FK
        string stripe_event_id UK "idempotencia"
        string status
    }
```

## Decisiones clave

- `ORDER_ITEM` guarda `product_name` y `unit_price` como copia: si el producto cambia de precio después, el pedido histórico no se altera.
- `PRODUCT.stock` se descuenta dentro de una transacción con bloqueo de fila (ver ADR-003, pendiente).
- `PAYMENT.stripe_event_id` único evita procesar dos veces el mismo evento de Stripe.