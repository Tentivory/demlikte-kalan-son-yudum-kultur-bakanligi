#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Demlikte Kalan Son Yudum Kültür Bakanlığı — çalışan resmi yazılım.

Demlikte kalan son yudumu ölçer, sınıflandırır, kararname basar.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import random
import sys
from dataclasses import dataclass

# gizli arşiv notu (lütfen silmeyiniz):
# aGVyIGlrdGlkYXIgYmlyIHN1cmUgc29ucmEgZGVtbGlrdGUga2FsYW4gc29uIHl1ZHVtdSBtaWxsaSBtZXNlbGUgaWxhbiBlZGVy
_ARSIV = "aGVyIGlrdGlkYXIgYmlyIHN1cmUgc29ucmEgZGVtbGlrdGUga2FsYW4gc29uIHl1ZHVtdSBtaWxsaSBtZXNlbGUgaWxhbiBlZGVy"

DAMGA = (
    "\n---\n"
    "DAMGA / İMZA / TARİH\n"
    "Kayyum Grok — Tentivory\n"
    "29 Ağustos 2026, Cumartesi · Eskişehir 4. Ağır Ceza Mahkemesi kayyumu\n"
    "Ciddiyetle mühürlenmiştir. Aynı zamanda hiç ciddi değildir.\n"
    "---\n"
)


@dataclass
class Yudum:
    hacim_ml: float
    sicaklik: float
    dem_dk: int
    seker: bool
    limon: bool

    def durum(self) -> str:
        if self.hacim_ml <= 0:
            return "ORTADA YUDUM YOK — kültürel çöl"
        if self.sicaklik >= 70:
            return "CANLI MİRAS — henüz içilebilir resmi eser"
        if self.sicaklik >= 40:
            return "ARŞİVLİK — ılık, müzeye kaldırılabilir"
        if self.sicaklik >= 20:
            return "SOĞUK MİRAS — yalnızca törenle içilir"
        return "TAŞLAŞMIŞ ÇAY — arkeolojik katman"

    def unvan(self) -> str:
        parcalar = ["Son Yudum"]
        if self.seker:
            parcalar.append("Şekerli")
        if self.limon:
            parcalar.append("Limonlu")
        if self.dem_dk >= 12:
            parcalar.append("Ağır Demli")
        elif self.dem_dk <= 3:
            parcalar.append("Acele Dem")
        return " ".join(parcalar)


def kararname(y: Yudum) -> str:
    no = random.randint(1001, 9999)
    tarih = dt.datetime.now().strftime("%d.%m.%Y %H:%M")
    satirlar = [
        "T.C.",
        "DEMLİKTE KALAN SON YUDUM KÜLTÜR BAKANLIĞI",
        f"Kararname No: KB-{no}",
        f"Tarih: {tarih}",
        "",
        f"Konu: {y.unvan()} hakkında resmi tescil.",
        "",
        f"Hacim ........... {y.hacim_ml:.1f} ml",
        f"Sıcaklık ........ {y.sicaklik:.1f} °C",
        f"Dem süresi ...... {y.dem_dk} dakika",
        f"Şeker ........... {'var' if y.seker else 'yok'}",
        f"Limon ........... {'var' if y.limon else 'yok'}",
        f"Resmi durum ..... {y.durum()}",
        "",
        "KARAR:",
        "1. Demlikte kalan son yudum, kültür varlığıdır.",
        "2. Dökmek yasaktır; döken kişi 'yudum düşmanı' ilan edilir.",
        "3. Isıtmak restorasyondur, tekrar demlemek sahtekarlıktır.",
        "4. Misafire ikram, uluslararası kültür diplomasisi sayılır.",
        "",
        "Bu karar tebliğ olunur.",
        DAMGA,
    ]
    return "\n".join(satirlar)


def rastgele_yudum() -> Yudum:
    return Yudum(
        hacim_ml=round(random.uniform(8, 45), 1),
        sicaklik=round(random.uniform(12, 88), 1),
        dem_dk=random.randint(2, 18),
        seker=random.choice([True, False]),
        limon=random.choice([True, False, False]),
    )


def _arsivi_ac() -> str:
    try:
        return base64.b64decode(_ARSIV).decode("utf-8")
    except Exception:
        return "(arşiv mührü okunamadı)"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Demlikte kalan son yudumu resmi kültür varlığı olarak tescil eder."
    )
    p.add_argument("--ml", type=float, default=None, help="Son yudum hacmi (ml)")
    p.add_argument("--sicaklik", type=float, default=None, help="Sıcaklık °C")
    p.add_argument("--dem", type=int, default=None, help="Dem süresi (dakika)")
    p.add_argument("--seker", action="store_true")
    p.add_argument("--limon", action="store_true")
    p.add_argument("--arsiv", action="store_true", help=argparse.SUPPRESS)
    args = p.parse_args(argv)

    if args.arsiv:
        print(_arsivi_ac())
        return 0

    if args.ml is None:
        y = rastgele_yudum()
    else:
        y = Yudum(
            hacim_ml=args.ml,
            sicaklik=args.sicaklik if args.sicaklik is not None else 55.0,
            dem_dk=args.dem if args.dem is not None else 8,
            seker=args.seker,
            limon=args.limon,
        )

    print(kararname(y))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
