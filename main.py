"""Chatbot di terminal. Jalankan: python main.py [--latih-ulang] [--debug]"""
import argparse
import os
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")  # jaringan sekecil ini lebih cepat di CPU

from chatbot import Chatbot

SINI = Path(__file__).parent


def chat(bot, debug=False):
    print("Mulai ngobrol dengan robot (ketik keluar untuk berhenti!)")
    while True:
        try:
            teks = input("Kamu: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if teks.lower() == "keluar":
            break
        if not teks:
            continue
        if debug:
            tag, yakin = bot.tebak(teks)
            print(f"  [{tag or 'tidak yakin'}, {yakin:.0%}]")
        print("Bot:", bot.balas(teks))


def main():
    p = argparse.ArgumentParser(description="Chatbot sederhana berbasis intent")
    p.add_argument("--intents", default=SINI / "intents.json", type=Path)
    p.add_argument("--model", default=SINI / "model", type=Path, help="folder penyimpanan model")
    p.add_argument("--latih-ulang", action="store_true", help="abaikan model tersimpan")
    p.add_argument("--debug", action="store_true", help="tampilkan tag dan keyakinan")
    a = p.parse_args()
    try:
        bot = Chatbot.siapkan(a.intents, a.model, a.latih_ulang)
    except (OSError, ValueError) as e:
        p.exit(1, f"Gagal menyiapkan chatbot: {e}\n")
    chat(bot, a.debug)


if __name__ == "__main__":
    main()
