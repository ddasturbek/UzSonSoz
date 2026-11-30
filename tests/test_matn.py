import pytest

from uzsonsoz import raqamlarni_sozga, sozlarni_raqamga


@pytest.mark.parametrize(
    ("matn", "kutilgan"),
    [
        ("Bozordan 3 ta olma va 2,5 kg un oldim.", "Bozordan uç ta olma va ikki butun öndan beş kg un oldim."),
        ("Narxi 2.5 dollar", "Narxi ikki butun öndan beş dollar"),
        ("Men 25-uyda, 3-qavatda yashayman.", "Men yigirma beşinçi uyda, uçinçi qavatda yashayman."),
        ("2026-yil", "Ikki ming yigirma oltinçi yil"),
        ("1-chi chorak", "Birinçi chorak"),
        ("5-inchi sinf", "Beşinçi sinf"),
        ("U 1- bo‘ldi", "U birinçi bo‘ldi"),
        ("5-10 kishi keldi", "Beş-ön kishi keldi"),
        ("5 - 10 kishi", "Beş - ön kishi"),
        ("2025-2026 o‘quv yili", "Ikki ming yigirma beş-ikki ming yigirma olti o‘quv yili"),
        ("Harorat -5 daraja, ertaga −12.", "Harorat minus beş daraja, ertaga minus ön ikki."),
        ("Narxi 1 000 000 so‘m", "Narxi million so‘m"),
        ("Narxi 1 250 000 so‘m", "Narxi million ikki yuz ellik ming so‘m"),
        ("0,75 litr", "Nol butun yuzdan yetmiş beş litr"),
        ("100 ta, 1000 ta", "Yuz ta, ming ta"),
        ("3 ta olma bor. 5 ta nok ham bor!", "Uç ta olma bor. Beş ta nok ham bor!"),
        ("Bugun 30-noyabr.", "Bugun öttizinçi noyabr."),
        # tegilmaydigan yozuvlar
        ("COVID-19 pandemiyasi", "COVID-19 pandemiyasi"),
        ("Sana: 30.11.2026, soat 12:30.", "Sana: 30.11.2026, soat 12:30."),
        ("A4 qog‘oz, 5kg, Python3", "A4 qog‘oz, 5kg, Python3"),
        ("Versiya 1.2.3", "Versiya 1.2.3"),
        ("007 agent", "007 agent"),
        ("Tel: +998 90 123 45 67", "Tel: +998 90 123 45 67"),
        ("Tel: (90) 123-45-67", "Tel: (90) 123-45-67"),
        ("1,2,3 va 4", "1,2,3 va tört"),
        ("1/2", "1/2"),
        ("10 000 000 000 000 000 000 000 ta", "10 000 000 000 000 000 000 000 ta"),
        ("", ""),
        ("Raqamsiz matn", "Raqamsiz matn"),
    ],
)
def test_raqamlarni_sozga(matn, kutilgan):
    assert raqamlarni_sozga(matn) == kutilgan


def test_raqamlarni_sozga_parametrlar():
    assert raqamlarni_sozga("x 100 ta", qisqa=False) == "x bir yuz ta"
    assert raqamlarni_sozga("x 1 000 ta", qisqa=False) == "x bir ming ta"
    # guruhlash o‘chirilsa har bir guruh alohida son; 000 nol bilan boshlangani uchun tegilmaydi
    assert raqamlarni_sozga("x 2 000 ta", guruhlash=False) == "x ikki 000 ta"
    assert raqamlarni_sozga("x 25 300 ta", guruhlash=False) == "x yigirma beş uç yuz ta"


@pytest.mark.parametrize(
    ("matn", "kutilgan"),
    [
        ("Bozordan uch ta olma va ikki yarim kg un oldim.", "Bozordan 3 ta olma va 2,5 kg un oldim."),
        ("Yigirma beshinchi uyda bir kuni", "25-uyda bir kuni"),
        ("bir ming to‘qqiz yuz to‘qson birinchi yil", "1991-yil"),
        ("Ikki Ming Yigirma Oltinchi yil", "2026-yil"),
        ("o‘n ikkinchi sinf", "12-sinf"),
        ("töqqizinçi qavat", "9-qavat"),
        ("birinchi, ikkinchi va uchinchi.", "1-, 2- va 3-."),
        ("U birinchi bo‘ldi", "U 1- bo‘ldi"),
        ("Ikkinchi yoki uchinchi o‘rin", "2- yoki 3-o‘rin"),
        ("besh-o‘n kishi", "5-10 kishi"),
        ("harorat minus besh daraja", "harorat -5 daraja"),
        ("to‘rtdan uch qismi", "3/4 qismi"),
        ("ikki butun uchdan bir", "2 1/3"),
        ("nol butun o‘ndan besh", "0,5"),
        ("uch butun yuzdan o‘n to‘rt", "3,14"),
        ("bir yarim soat", "1,5 soat"),
        ("Oʻn besh", "15"),
        ("O'N BESH", "15"),
        ("uch besh", "3 5"),
        ("Yigirma, o‘ttiz.", "20, 30."),
        ("million so‘m", "1000000 so‘m"),
        # ehtiyotkor rejim: yolg‘iz noaniq so‘zlar tegilmaydi
        ("Bir kuni", "Bir kuni"),
        ("uning yuzi, yuz kishi, yuz bir", "uning yuzi, yuz kishi, 101"),
        ("ming afsus", "ming afsus"),
        ("yarim yo‘l", "yarim yo‘l"),
        ("bir ming", "1000"),
        # son so‘ziga o‘xshash, lekin son emas
        ("o‘nta", "o‘nta"),
        ("birinchidan", "birinchidan"),
        ("Uchrashuv", "Uchrashuv"),
        ("", ""),
    ],
)
def test_sozlarni_raqamga(matn, kutilgan):
    assert sozlarni_raqamga(matn) == kutilgan


def test_sozlarni_raqamga_parametrlar():
    assert sozlarni_raqamga("bir kuni yuz kishi", ehtiyotkor=False) == "1 kuni 100 kishi"
    assert sozlarni_raqamga("ikki yarim", onli_belgi=".") == "2.5"


def test_ikki_tomonga():
    matn = "Men 25-uyda yashayman, 3 ta olma va 2,5 kg un oldim."
    assert sozlarni_raqamga(raqamlarni_sozga(matn)) == matn


@pytest.mark.parametrize("qiymat", [None, 5, b"abc"])
def test_notogri_tur(qiymat):
    with pytest.raises(TypeError):
        raqamlarni_sozga(qiymat)
    with pytest.raises(TypeError):
        sozlarni_raqamga(qiymat)
