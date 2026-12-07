import styles from "./kartu.module.css";

export default function KartuMatkul({
  kode,
  nama,
  sks,
  onAmbil,
  sudahDiambil,
}) {
  return (
    <article className={styles.kartu}>
      <h2>{nama}</h2>
      <p>Kode: {kode}</p>
      <p>SKS: {sks}</p>

      <button
        onClick={() => onAmbil({ kode, nama, sks })}
        disabled={sudahDiambil}
      >
        {sudahDiambil ? "Sudah Diambil" : "Ambil Mata Kuliah"}
      </button>
    </article>
  );
}