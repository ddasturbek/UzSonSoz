import random
from decimal import Decimal as D
from fractions import Fraction as F

import pytest

from uzsonsoz import kasr_sondan_sozga, kasr_sozdan_songa

ONLI = [
    (D("3.5"), "uç butun öndan beş"),
    (D("0.5"), "nol butun öndan beş"),
    (D("0.25"), "nol butun yuzdan yigirma beş"),
    (D("0.07"), "nol butun yuzdan yetti"),
    (D("2.50"), "ikki butun yuzdan ellik"),
    (D("0.001"), "nol butun mingdan bir"),
    (D("1.0001"), "bir butun ön mingdan bir"),
    (D("7.000003"), "yetti butun milliondan uç"),
    (D("-1.25"), "minus bir butun yuzdan yigirma beş"),
    (D("-0.5"), "minus nol butun öndan beş"),
    (D("12345.6789"), "ön ikki ming uç yuz qirq beş butun ön mingdan olti ming yetti yuz sakson töqqiz"),
]

ODDIY = [
    (F(3, 4), "törtdan uç"),
    (F(1, 3), "uçdan bir"),
    (F(2, 3), "uçdan ikki"),
    (F(1, 2), "ikkidan bir"),
    (F(5, 7), "yettidan beş"),
    (F(1, 20), "yigirmadan bir"),
    (F(7, 3), "ikki butun uçdan bir"),
    (F(-3, 4), "minus törtdan uç"),
    (F(1, 1000), "mingdan bir"),  # maxraj 10 ning darajasi bo‘lsa ham Fraction sifatida o‘qiladi
]


@pytest.mark.parametrize(("son", "soz"), ONLI)
def test_onli_kasr(son, soz):
    assert kasr_sondan_sozga(son) == soz
    natija = kasr_sozdan_songa(soz)
    assert isinstance(natija, D)
    assert natija == son
    assert str(natija) == str(son)  # raqamlar soni ham saqlanadi


@pytest.mark.parametrize(("son", "soz"), ODDIY[:-1])
def test_oddiy_kasr(son, soz):
    assert kasr_sondan_sozga(son) == soz
    natija = kasr_sozdan_songa(soz)
    assert isinstance(natija, F)
    assert natija == son


def test_maxraji_onning_darajasi_bolgan_oddiy_kasr():
    assert kasr_sondan_sozga(F(1, 1000)) == "mingdan bir"
    assert kasr_sozdan_songa("mingdan bir") == D("0.001")


@pytest.mark.parametrize(
    ("son", "soz"),
    [
        (3.5, "uç butun öndan beş"),
        (0.1, "nol butun öndan bir"),
        (-2.75, "minus ikki butun yuzdan yetmiş beş"),
        ("3.14", "uç butun yuzdan ön tört"),
        ("3,14", "uç butun yuzdan ön tört"),
        (" 0,5 ", "nol butun öndan beş"),
        (5, "beş"),
        (D("5"), "beş"),
        (D("5.0"), "beş"),
        (D("1E+3"), "ming"),
        (F(6, 3), "ikki"),
        (0, "nol"),
        (D("-0.0"), "nol"),
    ],
)
def test_turli_kirishlar(son, soz):
    assert kasr_sondan_sozga(son) == soz


@pytest.mark.parametrize(
    ("matn", "son"),
    [
        ("uch butun o‘ndan besh", D("3.5")),
        ("Uch Butun O'ndan Besh", D("3.5")),
        ("nol butun yuzdan yigirma besh", D("0.25")),
        ("to‘rtdan uch", F(3, 4)),
        ("to'rtdan bir", F(1, 4)),
        ("ikki yarim", D("2.5")),
        ("yarim", D("0.5")),
        ("minus bir yarim", D("-1.5")),
        ("yuz ming yarim", D("100000.5")),
        ("o‘n ikki", D("12")),
        ("nol", D("0")),
    ],
)
def test_joriy_lotin_va_boshqa_shakllar(matn, son):
    assert kasr_sozdan_songa(matn) == son


@pytest.mark.parametrize("qisqa", [True, False])
def test_aylanma_tasodifiy(qisqa):
    rnd = random.Random(2026)
    for _ in range(5000):
        xona = rnd.randint(1, 12)
        son = D(rnd.randint(-(10**15), 10**15)).scaleb(-xona)
        natija = kasr_sozdan_songa(kasr_sondan_sozga(son, qisqa=qisqa))
        assert natija == son
        if son != son.to_integral_value():  # kasr qismi nol bo‘lsa butun son sifatida o‘qiladi
            assert str(natija) == str(son)

        f = F(rnd.randint(-1000, 1000), rnd.choice([3, 6, 7, 9, 11, 12, 13, 99]))
        if f.denominator not in (1, 2, 5, 10):
            assert kasr_sozdan_songa(kasr_sondan_sozga(f, qisqa=qisqa)) == f


@pytest.mark.parametrize(
    "matn",
    [
        "",
        "butun",
        "uç butun",
        "uç butun beş",
        "butun öndan beş",
        "öndan",
        "öndan ön bir",  # surat maxrajdan katta
        "öndan ön",
        "noldan bir",
        "uç butun öndan beş minus",
        "minus minus bir",
        "salomdan bir",
        "uç butun ikki butun öndan bir",
    ],
)
def test_notogri_matn(matn):
    with pytest.raises(ValueError):
        kasr_sozdan_songa(matn)


@pytest.mark.parametrize("qiymat", ["abc", "1.2.3", float("nan"), float("inf"), D("Infinity"), "0.000000000000000000001"])
def test_notogri_qiymat(qiymat):
    with pytest.raises(ValueError):
        kasr_sondan_sozga(qiymat)


@pytest.mark.parametrize("qiymat", [True, None, [1], 1 + 2j])
def test_notogri_tur(qiymat):
    with pytest.raises(TypeError):
        kasr_sondan_sozga(qiymat)
    with pytest.raises(TypeError):
        kasr_sozdan_songa(1.5)
