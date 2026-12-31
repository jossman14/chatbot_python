"""Inti chatbot berbasis intent: teks -> kantong kata -> jaringan saraf -> tag."""
import hashlib
import json
import random
import re
from pathlib import Path

import numpy as np
from nltk.stem.lancaster import LancasterStemmer

FORMAT = 1  # naikkan bila tokenize() atau bentuk jaringan berubah
BATAS_YAKIN = 0.6
TIDAK_PAHAM = "Sorry, I don't understand that yet."

_stemmer = LancasterStemmer()


def tokenize(teks):
    """"What's up?" -> ["what", "up"] setelah stemming; tanda baca dibuang."""
    teks = teks.lower().replace("’", "'").replace("'", "")
    return [_stemmer.stem(kata) for kata in re.findall(r"\w+", teks)]


def bag_of_words(teks, kosakata):
    ada = set(tokenize(teks))
    return np.array([kata in ada for kata in kosakata], dtype="float32")


def muat_intents(path):
    """Baca intents.json dan tolak isi yang akan membuat chatbot gagal di tengah jalan."""
    intents = json.loads(Path(path).read_text(encoding="utf-8")).get("intents")
    if not isinstance(intents, list) or len(intents) < 2:
        raise ValueError("intents.json harus berisi minimal dua intent")
    tags = set()
    for intent in intents:
        tag = intent.get("tag")
        if not tag or tag in tags:
            raise ValueError(f"tag kosong atau ganda: {tag!r}")
        tags.add(tag)
        for kunci in ("patterns", "responses"):
            isi = intent.get(kunci)
            if not isinstance(isi, list) or not isi or not all(isinstance(t, str) and t.strip() for t in isi):
                raise ValueError(f"{kunci} pada tag {tag!r} harus daftar teks yang tidak kosong")
    return intents


def siapkan_data(intents):
    """Kembalikan (kosakata, label, x, y) untuk pelatihan."""
    kosakata = sorted({k for i in intents for p in i["patterns"] for k in tokenize(p)})
    label = sorted(i["tag"] for i in intents)
    pasangan = [(p, label.index(i["tag"])) for i in intents for p in i["patterns"]]
    x = np.stack([bag_of_words(p, kosakata) for p, _ in pasangan])
    y = np.array([n for _, n in pasangan])
    return kosakata, label, x, y


def sidik(intents):
    """Penanda isi latihan, supaya model lama tidak dipakai untuk intents yang sudah diubah."""
    latihan = [[i["tag"], i["patterns"]] for i in intents]
    return hashlib.sha256(json.dumps([FORMAT, latihan], ensure_ascii=False).encode()).hexdigest()[:16]


def latih(intents, epochs=300, seed=7):
    import keras

    keras.utils.set_random_seed(seed)
    kosakata, label, x, y = siapkan_data(intents)
    model = keras.Sequential([
        keras.Input((len(kosakata),)),
        keras.layers.Dense(8, activation="relu"),
        keras.layers.Dense(8, activation="relu"),
        keras.layers.Dense(len(label), activation="softmax"),
    ])
    model.compile(optimizer=keras.optimizers.Adam(0.01), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(x, y, epochs=epochs, batch_size=8, verbose=0)
    return model


class Chatbot:
    def __init__(self, model, intents, batas=BATAS_YAKIN):
        self.model = model
        self.batas = batas
        self.kosakata, self.label, _, _ = siapkan_data(intents)
        self.jawaban = {i["tag"]: i["responses"] for i in intents}

    @classmethod
    def siapkan(cls, path_intents, folder_model, latih_ulang=False, **opsi):
        """Pakai model tersimpan bila cocok dengan intents, selain itu latih dan simpan."""
        intents = muat_intents(path_intents)
        berkas = Path(folder_model) / f"model-{sidik(intents)}.keras"
        if berkas.exists() and not latih_ulang:
            import keras

            return cls(keras.models.load_model(berkas), intents, **opsi)
        model = latih(intents)
        berkas.parent.mkdir(parents=True, exist_ok=True)
        model.save(berkas)
        return cls(model, intents, **opsi)

    def tebak(self, teks):
        """Kembalikan (tag, keyakinan). Tag None bila tidak ada kata yang dikenal atau kurang yakin."""
        x = bag_of_words(teks, self.kosakata)
        if not x.any():
            return None, 0.0
        peluang = np.asarray(self.model(x[None], training=False))[0]
        n = int(peluang.argmax())
        yakin = float(peluang[n])
        return (self.label[n] if yakin >= self.batas else None), yakin

    def balas(self, teks):
        tag, _ = self.tebak(teks)
        return random.choice(self.jawaban[tag]) if tag else TIDAK_PAHAM
