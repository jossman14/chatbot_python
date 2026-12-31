# Riset

31 repo pembanding. Lisensi, bintang, dan tanggal push diambil dari API GitHub pada 31 Desember 2026. Yang dibaca hanya deskripsi, daftar berkas, dan bagian README yang relevan, bukan seluruh kodenya. Tidak ada kode yang disalin.

| Repo | Lisensi | Bintang | Push | Temuan | Keputusan |
|---|---|---|---|---|---|
| [RasaHQ/rasa](https://github.com/RasaHQ/rasa) | Apache-2.0 | 21427 | 2026-12 | README: dialog kini ditangani LLM, bukan lagi pelatihan intent | Tidak dipakai, terlalu besar untuk latihan ini |
| [gunthercox/ChatterBot](https://github.com/gunthercox/ChatterBot) | BSD-3-Clause | 14533 | 2026-12 | Mesin dialog lengkap dengan paket, tes, dan pyproject | Ide: tes dan pyproject |
| [snipsco/snips-nlu](https://github.com/snipsco/snips-nlu) | Apache-2.0 | 3975 | 2023-05 | Memisahkan pengenalan intent dari pengisian slot | Tidak dipakai, slot belum diperlukan |
| [botpress/botpress](https://github.com/botpress/botpress) | MIT | 15043 | 2026-12 | Platform agen dukungan pelanggan | Tidak dipakai |
| [tflearn/tflearn](https://github.com/tflearn/tflearn) | lain (lihat repo) | 9554 | 2024-05 | Push terakhir 2024-05; pustaka versi lama repo ini | Diganti Keras |
| [keras-team/keras](https://github.com/keras-team/keras) | Apache-2.0 | 64503 | 2026-12 | Keras 3, pengganti langsung dengan jaringan yang sama | Dipakai lewat TensorFlow |
| [keras-team/keras-io](https://github.com/keras-team/keras-io) | Apache-2.0 | 3033 | 2026-12 | Kumpulan contoh dan panduan resmi Keras | Rujukan API |
| [nltk/nltk](https://github.com/nltk/nltk) | Apache-2.0 | 14791 | 2026-12 | Lancaster Stemmer masih dirawat | Dipakai, tanpa unduhan korpus punkt |
| [patrickloeber/pytorch-chatbot](https://github.com/patrickloeber/pytorch-chatbot) | MIT | 433 | 2024-05 | Latih, model, dan obrolan dipisah berkas; intents.json bisa diubah lalu dilatih ulang | Ide: pemisahan inti dan antarmuka |
| [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) | BSD-3-Clause | 68858 | 2026-12 | Alternatif tanpa jaringan saraf | Tidak dipakai, tujuan repo belajar TensorFlow |
| [facebookresearch/fastText](https://github.com/facebookresearch/fastText) | MIT | 26483 | 2024-03 | Klasifikasi teks cepat; repo diarsipkan | Tidak dipakai |
| [clinc/oos-eval](https://github.com/clinc/oos-eval) | lain (lihat repo) | 232 | 2021-06 | Dataset khusus kalimat di luar cakupan | Ide: tes jawaban "tidak paham" |
| [alexa/massive](https://github.com/alexa/massive) | lain (lihat repo) | 585 | 2022-11 | Intent multibahasa, 52 bahasa | Tidak dipakai |
| [explosion/spaCy](https://github.com/explosion/spaCy) | MIT | 34186 | 2026-12 | Tokenisasi kelas produksi | Tidak dipakai, regex cukup |
| [deeppavlov/DeepPavlov](https://github.com/deeppavlov/DeepPavlov) | Apache-2.0 | 7007 | 2025-08 | README menyebut dukungan sampai Python 3.10 | Tidak dipakai |
| [cisco/mindmeld](https://github.com/cisco/mindmeld) | Apache-2.0 | 692 | 2026-07 | Butuh Python 3.6/3.7 dan Elasticsearch; diarsipkan | Tidak dipakai |
| [aichaos/rivescript-python](https://github.com/aichaos/rivescript-python) | MIT | 159 | 2021-11 | Chatbot berbasis aturan | Tidak dipakai |
| [wit-ai/pywit](https://github.com/wit-ai/pywit) | lain (lihat repo) | 1483 | 2026-08 | Klien layanan awan | Tidak dipakai, butuh kunci API |
| [huggingface/setfit](https://github.com/huggingface/setfit) | Apache-2.0 | 2894 | 2026-11 | Few-shot dengan sentence transformer | Tidak dipakai, model besar |
| [jaidevxr/intent-classifier-chatbot](https://github.com/jaidevxr/intent-classifier-chatbot) | tidak ada | 7 | 2026-08 | Data, model, dan app dipisah folder | Ide saja, tanpa lisensi |
| [ajajaquil/intent-classification-chatbot](https://github.com/ajajaquil/intent-classification-chatbot) | tidak ada | 2 | 2026-07 | Bentuknya hampir sama dengan repo ini (intents.json + main.py) | Pembanding, tanpa lisensi |
| [kanha165/LSTM-NLP-chatbot](https://github.com/kanha165/LSTM-NLP-chatbot) | tidak ada | 2 | 2026-05 | Menyimpan tokenizer dan label sebagai .pkl di repo | Dihindari: pickle diganti turunan dari intents.json |
| [BigDrewChicken/QTIP-FAQ-Chatbot-For-T.I.P.](https://github.com/BigDrewChicken/QTIP-FAQ-Chatbot-For-T.I.P.) | MIT | 2 | 2026-10 | Balasan bantuan bila model tidak yakin, dan berkas test_cases | Ide: batas keyakinan dan tes per kalimat |
| [Jetfire-dev/Intent-chatbot](https://github.com/Jetfire-dev/Intent-chatbot) | MIT | 1 | 2025-05 | Prapemrosesan dipisah; model .pkl ikut di-commit | Dihindari: model tidak di-commit |
| [L3m1K0uad10/Intent-Classification-Chatbot](https://github.com/L3m1K0uad10/Intent-Classification-Chatbot) | tidak ada | 1 | 2026-06 | Memakai CLINC150 | Tidak dipakai |
| [DhanuDevu/Chatbot-with-Deep-Learning-and-Flask](https://github.com/DhanuDevu/Chatbot-with-Deep-Learning-and-Flask) | tidak ada | 2 | 2026-03 | words.pkl, labels.pkl, dan database.db ikut di-commit | Dihindari |
| [StuartAshby/tensorflow-bag-of-words-text-classification](https://github.com/StuartAshby/tensorflow-bag-of-words-text-classification) | tidak ada | 7 | 2018-02 | Materi belajar kantong kata untuk pemula | Ide: README menjelaskan langkahnya |
| [Harshpatel44/nltk-chatbot](https://github.com/Harshpatel44/nltk-chatbot) | MIT | 4 | 2018-03 | Berkas .pyc ikut di-commit | Dihindari lewat .gitignore |
| [har07/PySastrawi](https://github.com/har07/PySastrawi) | MIT | 366 | 2026-05 | Stemmer bahasa Indonesia | Belum dipakai: intents masih bahasa Inggris |
| [IndoNLP/indonlu](https://github.com/IndoNLP/indonlu) | Apache-2.0 | 666 | 2024-11 | Tolok ukur NLP Indonesia | Belum dipakai, alasan sama |
| [pdwytr/muftibot](https://github.com/pdwytr/muftibot) | tidak ada | 2 | 2026-11 | Keras + kantong kata dengan ambang peluang dan jawaban cadangan | Ide: ambang keyakinan |
