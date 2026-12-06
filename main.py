from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title = "API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Halo! Server FastAPI P11 berhasil dijalankan."}

DATA = [
    {"kode":"IF25-22014", "nama":"Pengembangan Aplikasi Web", "sks": 3},
    {"kode":"IF25-22017", "nama":"Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode":"IF25-21099", "nama":"Kerja Praktik", "sks": 2},       
]

@app.get("/matkul")
def daftar(sks: int | None = None, batas: int = 13):
    hasil = [m for m in DATA if sks is None or m["sks"] == sks]
    return hasil[:batas]

@app.get("/matkul/{kode}")
def detail(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail="Mata Kuliah tidak ditemukan")

@app.get("/halo/{nama}")
def sapaan(nama: str):
    return {"message": f"Halo, {nama}! Selamat datang di API KRS."}
