from fastapi import FastAPI

app = FastAPI(title = "API KRS")


@app.get("/")
def read_root():
    return {"message": "Halo! Server FastAPI P11 berhasil dijalankan."}

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)
