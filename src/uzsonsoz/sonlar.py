"""Butun sonlarni so‘zga va so‘zlarni butun songa aylantirish."""

from __future__ import annotations

from .alifbo import normallashtir

__all__ = ["sondan_sozga", "sozdan_songa", "ENG_KATTA_SON"]

BIRLAR = ("", "bir", "ikki", "uç", "tört", "beş", "olti", "yetti", "sakkiz", "töqqiz")
ONLAR = ("", "ön", "yigirma", "öttiz", "qirq", "ellik", "oltmiş", "yetmiş", "sakson", "töqson")
YUZ = "yuz"
NOL = "nol"
MINUS = "minus"

# (daraja nomi, qiymati) - kattasidan kichigiga
DARAJALAR = (
    ("kvintillion", 10**18),
    ("kvadrillion", 10**15),
    ("trillion", 10**12),
    ("milliard", 10**9),
    ("million", 10**6),
    ("ming", 10**3),
)

#: Kutubxona so‘zga aylantira oladigan eng katta son (999 kvintillion ...).
ENG_KATTA_SON = 10**21 - 1

_BIR_QIYMAT = {soz: i for i, soz in enumerate(BIRLAR) if soz}
_ON_QIYMAT = {soz: i * 10 for i, soz in enumerate(ONLAR) if soz}
_DARAJA_QIYMAT = dict(DARAJALAR)


def _uch_xona(n: int, qisqa: bool) -> list[str]:
    """0..999 oralig‘idagi sonni so‘zlar ro‘yxatiga aylantiradi."""
    sozlar: list[str] = []
    yuzlar, qoldiq = divmod(n, 100)
    if yuzlar:
        if yuzlar > 1 or not qisqa:
            sozlar.append(BIRLAR[yuzlar])
        sozlar.append(YUZ)
    onlar, birlar = divmod(qoldiq, 10)
    if onlar:
        sozlar.append(ONLAR[onlar])
    if birlar:
        sozlar.append(BIRLAR[birlar])
    return sozlar


def _tekshir_butun(son: object, nomi: str = "son") -> int:
    # bool ham int'ning vorisi, lekin True/False son sifatida qabul qilinmaydi
    if isinstance(son, bool) or not isinstance(son, int):
        raise TypeError(f"{nomi} butun son (int) bo‘lishi kerak, {type(son).__name__} berildi")
    return son


def sondan_sozga(son: int, *, qisqa: bool = True) -> str:
    """Butun sonni yangi lotin yozuvidagi so‘zlarga aylantiradi.

    Args:
        son: ``-ENG_KATTA_SON`` dan ``ENG_KATTA_SON`` gacha bo‘lgan butun son.
        qisqa: ``True`` (standart) bo‘lsa, 100, 1000, 1 000 000 ... oldidagi
            "bir" tushirib qoldiriladi: ``"yuz"``, ``"ming"``. ``False``
            bo‘lsa ``"bir yuz"``, ``"bir ming"`` ko‘rinishida yoziladi.

    Raises:
        TypeError: ``son`` butun son bo‘lmasa.
        ValueError: ``son`` ruxsat etilgan oraliqdan tashqarida bo‘lsa.

    Misollar::

        >>> sondan_sozga(1984)
        'ming töqqiz yuz sakson tört'
        >>> sondan_sozga(-25)
        'minus yigirma beş'
        >>> sondan_sozga(100, qisqa=False)
        'bir yuz'
    """
    son = _tekshir_butun(son)
    if abs(son) > ENG_KATTA_SON:
        raise ValueError(f"son {-ENG_KATTA_SON} dan {ENG_KATTA_SON} gacha bo‘lishi kerak")
    if son == 0:
        return NOL

    sozlar: list[str] = [MINUS] if son < 0 else []
    qoldiq = abs(son)
    for nomi, qiymati in DARAJALAR:
        soni, qoldiq = divmod(qoldiq, qiymati)
        if soni:
            if soni > 1 or not qisqa:
                sozlar.extend(_uch_xona(soni, qisqa))
            sozlar.append(nomi)
    sozlar.extend(_uch_xona(qoldiq, qisqa))
    return " ".join(sozlar)


class _Guruh:
    """Uch xonali guruhni (0..999) bosqichma-bosqich yig‘uvchi yordamchi."""

    __slots__ = ("qiymat", "yuz", "on", "bir")

    def __init__(self) -> None:
        self.qiymat = 0
        self.yuz = self.on = self.bir = False


def sozdan_songa(matn: str) -> int:
    """So‘z bilan yozilgan sonni butun songa aylantiradi.

    Joriy lotin (``to‘qqiz``, ``o'ttiz``, ``besh``) va yangi lotin
    (``töqqiz``, ``öttiz``, ``beş``) yozuvlari, shuningdek har xil
    apostrof belgilari va harflarning katta-kichikligi farqlanmaydi.

    Raises:
        TypeError: ``matn`` satr bo‘lmasa.
        ValueError: matn to‘g‘ri tuzilgan son bo‘lmasa.

    Misollar::

        >>> sozdan_songa("Uch Ming Olti Yuz Qirq Yetti")
        3647
        >>> sozdan_songa("minus öttiz beş")
        -35
        >>> sozdan_songa("yuz ming")
        100000
    """
    if not isinstance(matn, str):
        raise TypeError(f"matn satr (str) bo‘lishi kerak, {type(matn).__name__} berildi")

    sozlar = normallashtir(matn).replace("-", " ").split()
    if not sozlar:
        raise ValueError("bo‘sh matn son emas")

    manfiy = sozlar[0] == MINUS
    if manfiy:
        sozlar = sozlar[1:]
        if not sozlar:
            raise ValueError("'minus' dan keyin son yozilmagan")

    if sozlar == [NOL]:
        return 0

    jami = 0
    oxirgi_daraja = 10**21  # har bir keyingi daraja oldingisidan kichik bo‘lishi kerak
    g = _Guruh()

    for soz in sozlar:
        if soz in _BIR_QIYMAT:
            if g.bir:
                raise ValueError(f"'{matn}': birlar ketma-ket kelgan ('{soz}')")
            g.qiymat += _BIR_QIYMAT[soz]
            g.bir = True
        elif soz in _ON_QIYMAT:
            if g.on or g.bir:
                raise ValueError(f"'{matn}': '{soz}' noto‘g‘ri joyda")
            g.qiymat += _ON_QIYMAT[soz]
            g.on = True
        elif soz == YUZ:
            if g.yuz or g.on:
                raise ValueError(f"'{matn}': 'yuz' noto‘g‘ri joyda")
            g.qiymat = (g.qiymat or 1) * 100
            g.yuz, g.bir = True, False
        elif soz in _DARAJA_QIYMAT:
            daraja = _DARAJA_QIYMAT[soz]
            if daraja >= oxirgi_daraja:
                raise ValueError(f"'{matn}': '{soz}' noto‘g‘ri joyda")
            jami += (g.qiymat or 1) * daraja
            oxirgi_daraja = daraja
            g = _Guruh()
        elif soz == NOL:
            raise ValueError(f"'{matn}': 'nol' boshqa sonlar bilan birga kelmaydi")
        else:
            raise ValueError(f"'{matn}': '{soz}' son so‘zi emas")

    jami += g.qiymat
    return -jami if manfiy else jami
