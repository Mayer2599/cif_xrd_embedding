Ringkasan
-------
Folder ini berisi skrip minimal untuk melatih model embedding XRD.

Quick start
-----------
1. Buat virtualenv dan install dependencies:

```bash
pip install -r training_embedding/requirements.txt
```

2. Jalankan latihan contoh (menggunakan file data default jika tersedia):

```bash
python training_embedding/train_embedding.py --data-x data/X_crystal.npy --data-y data/y_crystal.npy
```

Catatan
------
- Script ini adalah kerangka kerja sederhana: sesuaikan model dan loader untuk dataset Anda.
