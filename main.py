# Nama               : Andhika Fachrul Mubarrok
# Nim                : 10122379
# Kelas              : Pemrograman Android 4
# tanggal pengerjaan : 9 Agustus 2025

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Lagu(BaseModel):
    judul: str
    penyanyi: str

db_lagu = []

@app.get("/daftar-lagu", response_model=List[Lagu])
def tampilkan_buku():
    return db_lagu

@app.post("/tambah-lagu", response_model=Lagu)
def tambah_lagu(lagu: Lagu):
    db_lagu.append(lagu)
    return lagu