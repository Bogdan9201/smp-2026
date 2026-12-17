# ER-діаграма бази

```mermaid
erDiagram
    KNYZHKY ||--o{ VYDACHI : "видається"
    CHYTACHI ||--o{ VYDACHI : "бере"

    KNYZHKY {
        INTEGER id PK
        TEXT nazva
        TEXT avtor
        INTEGER rik
    }
    CHYTACHI {
        INTEGER id PK
        TEXT pib
    }
    VYDACHI {
        INTEGER id PK
        INTEGER knyzhka_id FK
        INTEGER chytach_id FK
        TEXT data_vydachi
        TEXT data_povernennia
    }
```