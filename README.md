**cif_xrd_embedding — Training XRD Embedding Models**

Abstrak
-------
Repositori ini menyimpan kerangka kerja dan artefak untuk pelatihan model embedding spektra difraksi sinar-X (XRD) berbasis representasi numerik dari data CIF/XRD. Tujuannya adalah menyediakan codebase minimal yang dapat digunakan untuk menyiapkan, melatih, dan menyimpan model embedding XRD yang selanjutnya dapat dipakai dalam retrieval, clustering, atau downstream classification.

Isi Utama
----------
- `training_embedding/` : Skrip pelatihan minimal, definisi dataset, model sederhana, dan konfigurasi. Direktori ini berfungsi sebagai paket eksperimen yang berdiri sendiri.
- `training_embedding/data/` : Salinan subset/arsip data CIF dan representasi terproses yang digunakan untuk eksperimen. Perhatian: folder ini dapat berukuran besar.
- `training_embedding/models/` : Model terlatih (state_dict) yang disimpan oleh skrip pelatihan.
- `training_embedding/result/module2*` : Hasil eksperimen berlabel `module2` yang disertakan untuk referensi dan verifikasi.

Kebutuhan Sistem
-----------------
- Python 3.9+ (direkomendasikan)
- PyTorch (lihat `training_embedding/requirements.txt`)
- Memori disk sesuai ukuran folder `training_embedding/data`

Cara Cepat (Quick Start)
------------------------
1. Buat virtual environment dan pasang dependensi:

```bash
python -m venv .venv
source .venv/bin/activate  # atau .venv\Scripts\activate pada Windows
pip install -r training_embedding/requirements.txt
```

2. Jalankan latihan contoh (menggunakan file .npy yang disediakan):

```bash
python training_embedding/train_embedding.py --data-x training_embedding/data/X_crystal.npy \
    --data-y training_embedding/data/y_crystal.npy
```

Catatan Teknis
--------------
- Skrip `train_embedding.py` menyediakan contoh pipeline minimal dan bukan implementasi produksi. Modifikasi arsitektur model, loss, dan strategi augmentasi diperlukan untuk aplikasi nyata.
- Jika ukuran data sangat besar, pertimbangkan menyimpan data di remote storage atau menempatkan file besar di `.gitignore` dan membagikannya melalui release atau storage terpisah.

Reproduksibilitas dan Etika
---------------------------
Sertakan versi package, seed eksperimen, dan konfigurasi (file `training_embedding/config.yaml`) saat mereproduksi hasil. Hindari mendorong data sensitif atau berlisensi tanpa izin.

Lisensi & Kontak
----------------
Repositori ini tidak menyertakan lisensi khusus; tambahkan file `LICENSE` jika diperlukan. Untuk pertanyaan teknis, kontak pemilik repositori.
