# Challenge 2: Add a Brand Model

Right now sneakers float in isolation. Add a `Brand` model and link it to `Sneaker`.

---

## Your Task

### 1. Add a `Brand` model in `models.py`

| Column | Type | Notes |
|--------|------|-------|
| `id` | Integer | primary key |
| `name` | String | unique, not null |
| `country` | String | not null |

### 2. Add a foreign key on `Sneaker`

Add `brand_id` as a foreign key pointing to `brands.id`.
Also add a `relationship` so you can navigate from a sneaker to its brand.

### 3. Add brand endpoints in `main.py`

- `GET /brands` — list all brands
- `GET /brands/{id}` — get one brand
- `POST /brands` — create a brand

### 4. Update `schemas.py`

- Add `BrandCreate` and `BrandResponse` Pydantic schemas
- Add `brand_id: int` to `SneakerCreate`
- Add `brand_id: int` to `SneakerResponse`

---

## Hints

```python
# models.py — foreign key
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Sneaker(Base):
    ...
    brand_id = Column(Integer, ForeignKey("brands.id"), nullable=False)
    brand = relationship("Brand", back_populates="sneakers")

class Brand(Base):
    ...
    sneakers = relationship("Sneaker", back_populates="brand")
```

After changing models the database schema is out of date. Reset it:
```bash
docker compose down -v   # deletes the volume (all data)
docker compose up -d     # fresh start
```

---

## Test It

1. `POST /brands` — create Nike
2. `POST /sneakers` — create a sneaker, pass the brand's `id` as `brand_id`
3. `GET /sneakers/1` — confirm `brand_id` appears in the response
4. Try creating a sneaker with a `brand_id` that doesn't exist — what happens?
