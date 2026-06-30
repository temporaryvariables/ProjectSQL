# Challenge 1: Complete the CRUD

## Getting Started

**1. Start the database**
```bash
docker compose up -d
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the API**
```bash
uvicorn main:app --reload
```

**4. Open the interactive docs:** http://localhost:8000/docs

---

## Your Task

`GET /sneakers`, `GET /sneakers/{id}`, and `POST /sneakers` are already working.

Implement the two stub endpoints in `main.py`:

### `PUT /sneakers/{id}`
Update an existing sneaker. Only the fields included in the request body should change (partial update).

### `DELETE /sneakers/{id}`
Delete a sneaker. Return no body, status `204`.

---

## Hints

- Find a record: `db.query(models.Sneaker).filter(models.Sneaker.id == sneaker_id).first()`
- If not found, raise: `HTTPException(status_code=404, detail="Sneaker not found")`
- **Update:** iterate the changed fields and apply them:
  ```python
  for key, value in sneaker.model_dump(exclude_unset=True).items():
      setattr(db_sneaker, key, value)
  db.commit()
  db.refresh(db_sneaker)
  ```
- **Delete:** `db.delete(db_sneaker)` → `db.commit()`

## Test It

Use the `/docs` UI to:
1. `POST /sneakers` — create a sneaker
2. `PUT /sneakers/1` — change only the price
3. `DELETE /sneakers/1` — confirm it's gone with `GET /sneakers/1`
