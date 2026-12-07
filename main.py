from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title = "API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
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

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)

class MatkulOut(MatkulIn):
    id: int


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(data: MatkulIn):
    for m in DATA:
        if m["kode"] == data.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah terdaftar"
            )

    matkul_baru = data.model_dump()
    matkul_baru["id"] = len(DATA) + 1

    DATA.append(matkul_baru)

    return matkul_baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def update_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            if data.kode != kode:
                for existing in DATA:
                    if existing["kode"] == data.kode:
                        raise HTTPException(
                            status_code=409,
                            detail="Kode mata kuliah sudah terdaftar"
                        )

            data_baru = data.model_dump()
            data_baru["id"] = m.get("id", i + 1)

            DATA[i] = data_baru
            return DATA[i]

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )

@app.delete("/matkul/{kode}")
def hapus_matkul(kode: str):
    for i, m in enumerate(DATA):
        if m["kode"] == kode:
            matkul_dihapus = DATA.pop(i)
            return {
                "message": "Mata kuliah berhasil dihapus",
                "data": matkul_dihapus
            }

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )