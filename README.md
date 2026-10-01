# Chatbot Python

Latihan membuat chatbot sederhana berbasis intent dengan Python, NLTK, dan TFLearn.

## Cara kerja

- `intents.json` berisi pola kalimat dan respons per tag (`greeting`, `goodbye`, `age`, `name`, `shop`, `hours`).
- Kalimat di-tokenize dengan NLTK, di-stem dengan Lancaster Stemmer, lalu diubah menjadi bag-of-words.
- Jaringan saraf kecil (2 hidden layer, 8 neuron) dilatih dengan TFLearn selama 1000 epoch; bot memilih respons acak dari tag yang diprediksi.
- `json-file.zip` berisi salinan `intents.json`.

## Cara menjalankan

```bash
pip install nltk numpy tflearn tensorflow
python -c "import nltk; nltk.download('punkt')"
python main.py
```

Ketik `keluar` untuk berhenti. Kode memakai API TensorFlow 1.x (`tensorflow.reset_default_graph()`), jadi butuh TensorFlow 1.x. Saat pertama dijalankan, skrip membuat `data.pickle` dan berkas model `model.tflearn*` (tidak disertakan di repo).
