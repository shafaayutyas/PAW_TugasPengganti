"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";

const JUMLAH_KARTU = 5;
const BATAS_SKS = 26;

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [pilihan, setPilihan] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Mengambil data mata kuliah dari JSON
  useEffect(() => {
    async function ambilData() {
      try {
        const response = await fetch("/matkul.json");

        if (!response.ok) {
          throw new Error("Gagal mengambil data mata kuliah");
        }

        const data = await response.json();
        setMatkul(data.slice(0, JUMLAH_KARTU));
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    ambilData();
  }, []);

  // Menghitung total SKS
  const totalSKS = pilihan.reduce(
    (total, item) => total + item.sks,
    0
  );

  // Mengambil mata kuliah
  function handleAmbil(item) {
    const sudahAda = pilihan.some(
      (pilihanItem) => pilihanItem.kode === item.kode
    );

    if (sudahAda) return;

    if (totalSKS + item.sks > BATAS_SKS) {
      alert("Pengambilan mata kuliah melebihi batas 26 SKS!");
      return;
    }

    setPilihan([...pilihan, item]);
  }

  return (
    <main style={{ padding: "30px", maxWidth: "900px", margin: "auto" }}>
      <h1>Mata Kuliah</h1>

      <section
        style={{
          padding: "15px",
          margin: "20px 0",
          backgroundColor: "#f3e8ff",
          borderRadius: "8px",
        }}
      >
        <h2>Total SKS: {totalSKS} / {BATAS_SKS}</h2>
        <p>Mata kuliah diambil: {pilihan.length}</p>
      </section>

      {loading && <p>Memuat data mata kuliah...</p>}

      {error && <p style={{ color: "red" }}>Gagal: {error}</p>}

      {!loading && !error && (
        <section>
          {matkul.map((item) => (
            <KartuMatkul
              key={item.kode}
              kode={item.kode}
              nama={item.nama}
              sks={item.sks}
              onAmbil={handleAmbil}
              sudahDiambil={pilihan.some(
                (pilihanItem) => pilihanItem.kode === item.kode
              )}
            />
          ))}
        </section>
      )}
    </main>
  );
}