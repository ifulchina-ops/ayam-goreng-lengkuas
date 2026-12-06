#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe.

Writes one concrete Indonesian recipe, Ayam Goreng Lengkuas, to
/output/entry.txt. The sealed gate checks the text is UTF-8 of
1 to 1000 characters; the judge compares recipes on concreteness,
authenticity, clarity, desirability and one-dish focus.
"""

import os

RECIPE = (
    "Ayam Goreng Lengkuas \u2014 ayam gurih empuk berkulit cokelat keemasan, "
    "bertabur kremesan lengkuas renyah wangi ketumbar-kunyit sejak "
    "suapan pertama.\n"
    "Untuk 4 orang \u00b7 45 menit\n"
    "Bahan: 800 g ayam potong 8; 150 g lengkuas muda parut kasar; "
    "6 bawang putih; 4 bawang merah; 3 kemiri sangrai; 1 sdm ketumbar "
    "sangrai; 2 cm kunyit; 2 cm jahe; 3 daun salam; 2 serai geprek; "
    "2 sdt garam; 1 sdt gula; 500 ml air kelapa; 500 ml minyak goreng.\n"
    "Cara: 1) Haluskan bawang putih, bawang merah, kemiri, ketumbar, "
    "kunyit, jahe; campur lengkuas parut. 2) Ungkep ayam dengan bumbu, "
    "daun salam, serai, garam, gula, air kelapa, api sedang 25 menit "
    "sampai empuk, air hampir habis, bumbu berminyak; angkat ayam, "
    "sisihkan bumbunya. 3) Panaskan minyak api sedang-besar "
    "(\u00b1170\u00b0C), goreng ayam 8\u201310 menit sampai cokelat keemasan, "
    "matang sampai tulang; tiriskan. 4) Goreng bumbu lengkuas api "
    "sedang 3\u20134 menit sambil diaduk sampai kering renyah wangi, "
    "jangan gosong. Taburkan di atas ayam; sajikan panas dengan "
    "nasi putih."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
