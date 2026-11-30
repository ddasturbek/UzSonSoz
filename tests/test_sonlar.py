import random

import pytest

from uzsonsoz import ENG_KATTA_SON, sondan_sozga, sozdan_songa

MISOLLAR = [
    (0, "nol"),
    (1, "bir"),
    (4, "tört"),
    (10, "ön"),
    (11, "ön bir"),
    (22, "yigirma ikki"),
    (30, "öttiz"),
    (99, "töqson töqqiz"),
    (100, "yuz"),
    (101, "yuz bir"),
    (200, "ikki yuz"),
    (335, "uç yuz öttiz beş"),
    (1000, "ming"),
    (1001, "ming bir"),
    (1100, "ming yuz"),
    (2000, "ikki ming"),
    (7996, "yetti ming töqqiz yuz töqson olti"),
    (100_000, "yuz ming"),
    (681_674, "olti yuz sakson bir ming olti yuz yetmiş tört"),
    (1_000_000, "million"),
    (1_001_000, "million ming"),
    (2_000_001, "ikki million bir"),
    (645_842_780, "olti yuz qirq beş million sakkiz yuz qirq ikki ming yetti yuz sakson"),
    (10**9, "milliard"),
    (10**12, "trillion"),
    (5 * 10**15, "beş kvadrillion"),
    (10**18, "kvintillion"),
    (-1, "minus bir"),
    (-1000, "minus ming"),
]


@pytest.mark.parametrize(("son", "soz"), MISOLLAR)
def test_sondan_sozga(son, soz):
    assert sondan_sozga(son) == soz


@pytest.mark.parametrize(("son", "soz"), MISOLLAR)
def test_sozdan_songa(son, soz):
    assert sozdan_songa(soz) == son


@pytest.mark.parametrize(
    ("son", "soz"),
    [
        (100, "bir yuz"),
        (1000, "bir ming"),
        (1_100_100, "bir million bir yuz ming bir yuz"),
    ],
)
def test_qisqa_emas(son, soz):
    assert sondan_sozga(son, qisqa=False) == soz
    assert sozdan_songa(soz) == son


def test_eng_katta_son():
    assert sozdan_songa(sondan_sozga(ENG_KATTA_SON)) == ENG_KATTA_SON
    assert sozdan_songa(sondan_sozga(-ENG_KATTA_SON)) == -ENG_KATTA_SON
    with pytest.raises(ValueError):
        sondan_sozga(ENG_KATTA_SON + 1)
    with pytest.raises(ValueError):
        sondan_sozga(-ENG_KATTA_SON - 1)


def test_aylanma_kichik_sonlar():
    for son in range(-1000, 20_001):
        assert sozdan_songa(sondan_sozga(son)) == son


@pytest.mark.parametrize("qisqa", [True, False])
def test_aylanma_tasodifiy(qisqa):
    rnd = random.Random(2026)
    for _ in range(20_000):
        son = rnd.randint(-ENG_KATTA_SON, ENG_KATTA_SON) // 10 ** rnd.randint(0, 20)
        assert sozdan_songa(sondan_sozga(son, qisqa=qisqa)) == son


@pytest.mark.parametrize(
    "matn",
    [
        "Uch Ming Olti Yuz Qirq Yetti",
        "uch ming olti yuz qirq yetti",
        "UÇ MING OLTI YUZ QIRQ YETTI",
        "  uç   ming olti yuz qirq yetti  ",
    ],
)
def test_katta_kichik_harf_va_bosliq(matn):
    assert sozdan_songa(matn) == 3647


@pytest.mark.parametrize(
    "matn",
    [
        "to‘qqiz yuz o‘ttiz besh",  # joriy lotin, ‘ (U+2018)
        "to'qqiz yuz o'ttiz besh",  # oddiy apostrof
        "to`qqiz yuz o`ttiz besh",  # teskari tirnoq
        "toʻqqiz yuz oʻttiz besh",  # ʻ (U+02BB) - rasmiy belgi
        "toʼqqiz yuz oʼttiz besh",  # ʼ (U+02BC)
        "to’qqiz yuz o’ttiz besh",  # ’ (U+2019)
        "töqqiz yuz öttiz beş",  # yangi lotin
        "TÖQQIZ YUZ ÖTTIZ BEŞ",
        "töqqiz yuz öttiz beş",  # NFD (birikuvchi belgilar)
        "töqqiz yuz o‘ttiz besh",  # aralash yozuv
    ],
)
def test_ikki_lotin_yozuvi(matn):
    assert sozdan_songa(matn) == 935


def test_joriy_lotindagi_barcha_sozlar():
    assert sozdan_songa("to‘rt ming olti yuz yetmish uch") == 4673
    assert sozdan_songa("oltmish besh") == 65
    assert sozdan_songa("to‘qson") == 90
    assert sozdan_songa("Sakson Sakkiz") == 88


def test_chiziqcha_bilan():
    assert sozdan_songa("yigirma-beş") == 25


@pytest.mark.parametrize(
    "matn",
    [
        "",
        "   ",
        "minus",
        "salom",
        "Boshqa so‘z",
        "bir ikki",
        "ikki ön",
        "ön yigirma",
        "yuz yuz",
        "ön yuz",
        "ming ming",
        "ming million",
        "bir ming bir ming",
        "nol bir",
        "bir nol",
        "yigirma beş olma",
    ],
)
def test_notogri_matn(matn):
    with pytest.raises(ValueError):
        sozdan_songa(matn)


@pytest.mark.parametrize("qiymat", [True, False, 7.5, "12", None, [1]])
def test_sondan_sozga_notogri_tur(qiymat):
    with pytest.raises(TypeError):
        sondan_sozga(qiymat)


@pytest.mark.parametrize("qiymat", [12, 7.5, None, b"bir"])
def test_sozdan_songa_notogri_tur(qiymat):
    with pytest.raises(TypeError):
        sozdan_songa(qiymat)
