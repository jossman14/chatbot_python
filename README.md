# Chatbot Python

Latihan membuat chatbot berbasis intent dengan TensorFlow (Keras) dan NLTK. Isi `intents.json` berasal dari tutorial Tech With Tim, jadi botnya berbahasa Inggris dan memperkenalkan diri sebagai Tim.

## Menjalankan

Butuh Python 3.10 sampai 3.13.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Ketik `keluar` untuk berhenti. Pelatihan berjalan sekali, lalu modelnya disimpan di `model/`. Bila `patterns` atau `tag` di `intents.json` diubah, model dilatih ulang sendiri.

| Opsi | Guna |
|---|---|
| `--debug` | tampilkan tag yang ditebak dan keyakinannya |
| `--latih-ulang` | abaikan model tersimpan |
| `--intents`, `--model` | pakai berkas intents atau folder model lain |

## Cara kerja

1. Kalimat dipecah per kata, dijadikan huruf kecil, lalu diambil akarnya (Lancaster Stemmer).
2. Kalimat menjadi kantong kata: 1 bila kata dari kosakata muncul, 0 bila tidak.
3. Jaringan kecil (dua lapis, masing-masing 8 neuron) menebak tag, dan bot memilih satu jawaban acak dari tag itu.
4. Bila tidak ada kata yang dikenal atau keyakinan di bawah 60%, bot mengaku tidak paham.

Batasnya: data latihnya hanya 26 kalimat. Kalimat di luar topik yang memakai kata umum seperti "what" atau "you" masih bisa ditebak keliru.

## Tes

```bash
pip install -r requirements-dev.txt
ruff check . && pytest
```
