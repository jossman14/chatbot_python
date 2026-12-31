import json
import subprocess
import sys
from pathlib import Path

import pytest

import chatbot
from chatbot import TIDAK_PAHAM, Chatbot, bag_of_words, muat_intents, siapkan_data, sidik, tokenize

AKAR = Path(__file__).parent.parent
INTENTS = AKAR / "intents.json"


@pytest.fixture(scope="session")
def folder(tmp_path_factory):
    return tmp_path_factory.mktemp("model")


@pytest.fixture(scope="session")
def bot(folder):
    return Chatbot.siapkan(INTENTS, folder)


def test_tokenize_per_kata_bukan_per_huruf():
    assert tokenize("What's your name?") == tokenize("whats YOUR name")
    assert len(tokenize("how old is tim")) == 4


def test_setiap_pola_punya_ciri():
    # Dulu kalimat dipecah per huruf sehingga hampir semua vektor latihan kosong.
    _, _, x, y = siapkan_data(muat_intents(INTENTS))
    assert x.any(axis=1).all()
    assert len(x) == len(y)
    assert len({tuple(b) for b in x}) == len(x)


def test_semua_pola_latihan_dikenali(bot):
    for intent in muat_intents(INTENTS):
        for pola in intent["patterns"]:
            assert bot.tebak(pola)[0] == intent["tag"], pola


@pytest.mark.parametrize("teks, tag", [
    ("hello there", "greeting"),
    ("goodbye tim", "goodbye"),
    ("tell me your name", "name"),
    ("how old are you?", "age"),
    ("what are your opening hours", "hours"),
])
def test_kalimat_baru(bot, teks, tag):
    assert bot.tebak(teks)[0] == tag


@pytest.mark.parametrize("teks", ["", "???", "zzz qqq", "🙂"])
def test_tidak_menebak_bila_tidak_ada_kata_dikenal(bot, teks):
    assert bot.tebak(teks) == (None, 0.0)
    assert bot.balas(teks) == TIDAK_PAHAM


def test_batas_keyakinan(bot):
    ketat = Chatbot(bot.model, muat_intents(INTENTS), batas=1.01)
    assert ketat.balas("hello") == TIDAK_PAHAM


def test_model_tersimpan_dipakai_lagi(bot, folder, monkeypatch):
    monkeypatch.setattr(chatbot, "latih", lambda *_: pytest.fail("tidak boleh melatih ulang"))
    lain = Chatbot.siapkan(INTENTS, folder)
    assert lain.tebak("hello") == pytest.approx(bot.tebak("hello"))


def test_sidik_berubah_bila_pola_berubah_tetapi_tidak_bila_jawaban_berubah():
    a, b, c = (muat_intents(INTENTS) for _ in range(3))
    b[0]["patterns"].append("howdy")
    c[0]["responses"].append("Hey!")
    assert sidik(a) != sidik(b)
    assert sidik(a) == sidik(c)


@pytest.mark.parametrize("isi", [
    {},
    {"intents": [{"tag": "a", "patterns": ["x"], "responses": ["y"]}]},
    {"intents": [{"tag": "a", "patterns": ["x"], "responses": ["y"]}] * 2},
    {"intents": [{"tag": "a", "patterns": ["x"], "responses": ["y"]}, {"tag": "b", "patterns": ["x"], "responses": []}]},
])
def test_intents_rusak_ditolak(tmp_path, isi):
    f = tmp_path / "intents.json"
    f.write_text(json.dumps(isi))
    with pytest.raises(ValueError):
        muat_intents(f)


def test_bag_of_words_mengabaikan_kata_asing():
    assert bag_of_words("hello zzz", ["hello", "nam"]).tolist() == [1, 0]


def test_cli_dari_folder_lain(folder, bot, tmp_path):
    h = subprocess.run([sys.executable, AKAR / "main.py", "--model", folder, "--debug"], check=False, input="hello\n\nzzz\nKELUAR\n",
                       capture_output=True, text=True, cwd=tmp_path, timeout=100)
    assert h.returncode == 0, h.stderr
    assert "[greeting" in h.stdout
    assert TIDAK_PAHAM in h.stdout
