# Data Directory Guide

Folder ini adalah pusat manajemen data proyek.

## Isi Utama
- `cif_raw/`: CIF mentah skala besar.
- `cif_raw_mp/`: CIF mentah dari sumber MP/sampling.
- `cif_clean/`: CIF yang sudah dibersihkan dan siap proses.
- `xrd_simulated/`: sinyal XRD hasil simulasi (`.npy`).
- `embeddings/`: basis embedding (`embedding_database.npy`, `embedding_labels.npy`).
- `xrd_fingerprint_db.json`: indeks puncak XRD untuk matching cepat.
- `cif_metadata.csv`: metadata struktur.
- `crystal_labels.json`, `X_crystal.npy`, `y_crystal.npy`: label/fitur dataset.

## Aturan Manajemen Data
- Jangan campur data mentah dan data olahan di luar folder yang sudah ditentukan.
- Jangan simpan hasil runtime modul di folder ini; gunakan `result/` atau `output/`.
- Pertahankan format file saat menambah dataset baru agar pipeline tetap kompatibel.

## Praktik Replikasi
- Saat meniru proyek, isi minimal yang dibutuhkan:
  - `cif_clean/`
  - `xrd_simulated/`
  - `embeddings/`
  - `xrd_fingerprint_db.json`
