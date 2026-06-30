# Challenge 3: Search & Filter

`GET /sneakers` currently returns everything. Add optional query parameters to filter results.

---

## Your Task

Update `get_sneakers` in `main.py` to support these optional filters:

| Parameter | Type | Behaviour |
|-----------|------|-----------|
| `colorway` | `str` | case-insensitive partial match |
| `brand_id` | `int` | exact match |
| `min_price` | `float` | price >= value |
| `max_price` | `float` | price <= value |

All parameters are optional — if omitted, that filter is not applied.

---

## Hints

Add the parameters to the function signature:
```python
def get_sneakers(
    colorway: str | None = None,
    brand_id: int | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    db: Session = Depends(get_db),
):
```

Build the query conditionally:
```python
query = db.query(models.Sneaker)

if colorway:
    query = query.filter(models.Sneaker.colorway.ilike(f"%{colorway}%"))
if brand_id:
    query = query.filter(models.Sneaker.brand_id == brand_id)
# add min_price and max_price yourself

return query.all()
```

FastAPI automatically picks up function parameters as query parameters — no extra decorators needed.

---

## Test It

Try these URLs in the `/docs` UI or your browser:

- `GET /sneakers?colorway=black`
- `GET /sneakers?brand_id=1`
- `GET /sneakers?min_price=100&max_price=300`
- `GET /sneakers?colorway=white&min_price=50`

**Bonus:** What SQL does each query generate? Uncomment `echo=True` in `database.py` and check your terminal.
