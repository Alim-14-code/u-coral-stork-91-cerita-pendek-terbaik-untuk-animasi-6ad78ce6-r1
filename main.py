#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (max 1000 characters) to /output/entry.txt.
The story is written to be visualised shot by shot as an AI animation:
a nine-year-old girl, a yellow bulldozer at the end of the alley, a
doomed grandmother's house, a tape recorder full of small household
sounds, and a paper fish kite that carries those sounds into a grey
sky one last time while the neighbours film it on their phones.
"""
import os

STORY = (
    "Pagi itu buldoser kuning sudah menunggu di ujung gang. Rumah Nenek "
    "akan dirobohkan sebelum zuhur. Laras, sembilan tahun, tidak menangis. "
    "Ia memegang perekam kaset tua ayahnya dan berjalan pelan menyusuri "
    "rumah: engsel pintu yang berdecit, ketel yang mendesis, ayam jantan "
    "di kandang bambu, dan tawa Nenek dari dapur, yang direkamnya minggu "
    "lalu. Di atap, ia menempelkan pengeras suara kecil ke layang-layang "
    "kertas minyak bergambar ikan. Saat buldoser maju, Laras melepaskan "
    "layang-layang itu. Rumah itu bernyanyi untuk terakhir kalinya \u2014 "
    "decit, desis, tawa \u2014 sementara layang-layang ikan berenang di "
    "langit abu-abu, dan para tetangga yang menonton diam-diam mengangkat "
    "ponsel mereka, merekam suara rumah yang sudah tidak ada."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
