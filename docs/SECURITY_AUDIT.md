# Audit keamanan (31 Desember 2026)

Program terminal lokal: tanpa jaringan, akun, atau basis data.

| Tingkat | Temuan | Status |
|---|---|---|
| Rendah | `data.pickle` dimuat dari folder kerja. Pickle menjalankan kode, jadi berkas titipan di folder itu bisa mengeksekusi perintah | Dihapus. Kosakata diturunkan dari `intents.json`, model memakai format `.keras` |
| Rendah | `except:` kosong menyembunyikan semua galat, termasuk berkas rusak | Diganti pemeriksaan isi `intents.json` |
| Info | TFLearn dan TensorFlow 1.x tidak lagi mendapat perbaikan keamanan | Diganti TensorFlow 2 |

Pemindaian: gitleaks pada seluruh riwayat 0 temuan. Hasil OSV-Scanner dan Semgrep ada di deskripsi PR.
