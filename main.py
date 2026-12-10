#!/usr/bin/env python3
# Pilihan final E6: uang jajan dua ribu buat ongkos angkot pulang.
# Adegan ini berulang tiap pagi sebelum berangkat sekolah, jadi memang
# kalimat yang Ibu ulang terus. Nominal dua ribu, ongkos angkot, dan es
# mambo di depan gerbang sekolah itu detail yang cuma Ibu ini yang
# hafal persis, dan larangannya masuk akal: sekali jajan habis, anak
# jalan kaki pulang. Ritual harian + nominal persis + tempat persis +
# akibat persis bikin kalimat ini terdengar seperti suara Ibu sungguhan.
import os

ENTRY = "Uang jajan dua ribu itu buat ongkos angkot pulang, jangan dibelikan es mambo di depan gerbang sekolah!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY + "\n")
