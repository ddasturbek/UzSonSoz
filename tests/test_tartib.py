import pytest

from uzsonsoz import tartib_sondan_sozga, tartib_sozdan_songa

MISOLLAR = [
    (0, "nolinçi"),
    (1, "birinçi"),
    (2, "ikkinçi"),
    (3, "uçinçi"),
    (4, "törtinçi"),
    (5, "beşinçi"),
    (6, "oltinçi"),
    (7, "yettinçi"),
    (8, "sakkizinçi"),
    (9, "töqqizinçi"),
    (10, "öninçi"),
    (20, "yigirmançi"),
    (30, "öttizinçi"),
    (40, "qirqinçi"),
    (50, "elliginçi"),
    (60, "oltmişinçi"),
    (70, "yetmişinçi"),
    (80, "saksoninçi"),
    (90, "töqsoninçi"),
    (100, "yuzinçi"),
    (1000, "minginçi"),
    (10**6, "millioninçi"),
    (21, "yigirma birinçi"),
    (150, "yuz elliginçi"),
    (1991, "ming töqqiz yuz töqson birinçi"),
    (2026, "ikki ming yigirma oltinçi"),
]


@pytest.mark.parametrize(("son", "soz"), MISOLLAR)
def test_tartib_sondan_sozga(son, soz):
    assert tartib_sondan_sozga(son) == soz


@pytest.mark.parametrize(("son", "soz"), MISOLLAR)
def test_tartib_sozdan_songa(son, soz):
    assert tartib_sozdan_songa(soz) == son


@pytest.mark.parametrize(
    ("matn", "son"),
    [
        ("birinchi", 1),
        ("Yigirma Beshinchi", 25),
        ("to‘qqizinchi", 9),
        ("to'rtinchi", 4),
        ("o‘ninchi", 10),
        ("yuz elliginchi", 150),
        ("ellikinchi", 50),  # keng tarqalgan xato yozuv ham tushuniladi
        ("UCHINCHI", 3),
    ],
)
def test_joriy_lotin(matn, son):
    assert tartib_sozdan_songa(matn) == son


def test_qisqa_emas():
    assert tartib_sondan_sozga(100, qisqa=False) == "bir yuzinçi"
    assert tartib_sozdan_songa("bir yuzinçi") == 100


def test_aylanma():
    for son in range(0, 5001):
        assert tartib_sozdan_songa(tartib_sondan_sozga(son)) == son


@pytest.mark.parametrize(
    "matn",
    ["", "bir", "birinçi ikki", "inçi", "nçi", "salominçi", "ikkiinçi", "birnçi", "minus birinçi", "uç birinçi"],
)
def test_notogri(matn):
    with pytest.raises(ValueError):
        tartib_sozdan_songa(matn)


@pytest.mark.parametrize("qiymat", [-1, -100])
def test_manfiy(qiymat):
    with pytest.raises(ValueError):
        tartib_sondan_sozga(qiymat)


@pytest.mark.parametrize("qiymat", [True, 1.0, None])
def test_notogri_tur(qiymat):
    with pytest.raises(TypeError):
        tartib_sondan_sozga(qiymat)
    with pytest.raises(TypeError):
        tartib_sozdan_songa(1)


@pytest.mark.parametrize(("son", "soz"), [("1-", "birinçi"), ("20-", "yigirmançi"), (" 25- ", "yigirma beşinçi"), ("2026-", "ikki ming yigirma oltinçi")])
def test_chiziqchali_kirish(son, soz):
    assert tartib_sondan_sozga(son) == soz


@pytest.mark.parametrize("son", ["25", "-25", "25--", "yigirma-", "2.5-", ""])
def test_chiziqchali_kirish_notogri(son):
    with pytest.raises(ValueError):
        tartib_sondan_sozga(son)


def test_chiziqcha_bilan_chiqish():
    assert tartib_sozdan_songa("Yigirma beshinchi", chiziqcha=True) == "25-"
    assert tartib_sozdan_songa("to‘qqizinchi", chiziqcha=True) == "9-"
    assert tartib_sozdan_songa("to‘qqizinchi") == 9
    for son in range(0, 300):
        assert tartib_sondan_sozga(tartib_sozdan_songa(tartib_sondan_sozga(son), chiziqcha=True)) == tartib_sondan_sozga(son)
