from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine
import models
import schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sneaker API")


# ── Working endpoints ──────────────────────────────────────────────────────────

@app.get("/sneakers", response_model=list[schemas.SneakerResponse])
def get_sneakers(db: Session = Depends(get_db)):
    return db.query(models.Sneaker).all()


@app.get("/sneakers/{sneaker_id}", response_model=schemas.SneakerResponse)
def get_sneaker(sneaker_id: int, db: Session = Depends(get_db)):
    sneaker = db.query(models.Sneaker).filter(models.Sneaker.id == sneaker_id).first()
    if not sneaker:
        raise HTTPException(status_code=404, detail="Sneaker not found")
    return sneaker


@app.post("/sneakers", response_model=schemas.SneakerResponse, status_code=201)
def create_sneaker(sneaker: schemas.SneakerCreate, db: Session = Depends(get_db)):
    db_sneaker = models.Sneaker(**sneaker.model_dump())
    db.add(db_sneaker)
    db.commit()
    db.refresh(db_sneaker)
    return db_sneaker


# ── Challenge 1: Implement these two endpoints ─────────────────────────────────

@app.put("/sneakers/{sneaker_id}", response_model=schemas.SneakerResponse)
def update_sneaker(sneaker_id: int, sneaker: schemas.SneakerUpdate, db: Session = Depends(get_db)):
    # TODO: see challenges/challenge_1.md
    raise HTTPException(status_code=501, detail="Not implemented – Challenge 1")


@app.delete("/sneakers/{sneaker_id}", status_code=204)
def delete_sneaker(sneaker_id: int, db: Session = Depends(get_db)):
    # TODO: see challenges/challenge_1.md
    raise HTTPException(status_code=501, detail="Not implemented – Challenge 1")


# ── Challenge 2: Add brand endpoints here ─────────────────────────────────────


# ── Challenge 3: Add query parameters to get_sneakers above ───────────────────
