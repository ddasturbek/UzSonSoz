"""Kasr sonlar: uç butun öndan beş (3.5), törtdan uç (3/4) ..."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from fractions import Fraction
from typing import Union

from .alifbo import normallashtir
from .sonlar import ENG_KATTA_SON, MINUS, sondan_sozga, sozdan_songa

__all__ = ["kasr_sondan_sozga", "kasr_sozdan_songa", "Kasr"]

#: kasr_sondan_sozga() qabul qiladigan turlar
Kasr = Union[Decimal, Fraction, float, int, str]

BUTUN = "butun"
YARIM = "yarim"
_DAN = "dan"
#: o‘nli kasrda verguldan keyin ko‘pi bilan nechta raqam bo‘lishi mumkin
ENG_KOP_XONA = 20


def _maxraj_sozi(maxraj: int, qisqa: bool) -> str:
    """Maxrajni chiqish kelishigida yozadi: 10 -> 'öndan', 3 -> 'uçdan'."""
    return sondan_sozga(maxraj, qisqa=qisqa) + _DAN


def _decimalga(son: Decimal | float | int | str) -> Decimal:
    if isinstance(son, float):
        son = repr(son)  # 0.1 -> '0.1' (0.1000000000000000055... emas)
    if isinstance(son, str):
        matn = son.strip().replace(" ", "").replace(" ", "")
        if matn.count(",") == 1 and "." not in matn:
            matn = matn.replace(",", ".")  # o‘zbekcha yozuv: 3,5
        try:
            son = Decimal(matn)
        except InvalidOperation:
            raise ValueError(f"'{son}' son emas") from None
    elif isinstance(son, int):
        son = Decimal(son)
    if not son.is_finite():
        raise ValueError("cheksiz yoki NaN qiymatni so‘zga aylantirib bo‘lmaydi")
    return son


def kasr_sondan_sozga(son: Kasr, *, qisqa: bool = True) -> str:
    """Kasr sonni so‘zga aylantiradi.

    * ``Decimal``, ``float``, ``int`` yoki ``"3.14"`` / ``"3,14"`` satri o‘nli
      kasr sifatida o‘qiladi: ``uç butun yuzdan ön tört``. Kasr qismidagi
      raqamlar soni saqlanadi: ``"2.50"`` -> ``ikki butun yuzdan ellik``.
    * ``fractions.Fraction`` oddiy kasr sifatida o‘qiladi: ``Fraction(3, 4)``
      -> ``törtdan uç``; noto‘g‘ri kasr butun qismi ajratib o‘qiladi.

    Raises:
        TypeError: qiymat turi qo‘llab-quvvatlanmasa (masalan, ``bool``).
        ValueError: qiymat son bo‘lmasa, cheksiz bo‘lsa yoki juda katta bo‘lsa.

    Misollar::

        >>> kasr_sondan_sozga(3.5)
        'uç butun öndan beş'
        >>> kasr_sondan_sozga("-0,05")
        'minus nol butun yuzdan beş'
        >>> from fractions import Fraction
        >>> kasr_sondan_sozga(Fraction(7, 3))
        'ikki butun uçdan bir'
    """
    if isinstance(son, bool) or not isinstance(son, (Decimal, Fraction, float, int, str)):
        raise TypeError(f"kasr son kutilgan edi, {type(son).__name__} berildi")

    if isinstance(son, Fraction):
        manfiy = son < 0
        butun, surat = divmod(abs(son.numerator), son.denominator)
        maxraj = son.denominator
    else:
        d = _decimalga(son)
        manfiy = d.is_signed() and d != 0
        _, raqamlar, daraja = abs(d).as_tuple()
        xona = max(0, -daraja)
        if xona > ENG_KOP_XONA:
            raise ValueError(f"verguldan keyin ko‘pi bilan {ENG_KOP_XONA} ta raqam bo‘lishi mumkin")
        maxraj = 10**xona
        butun, surat = divmod(int(abs(d).scaleb(xona)), maxraj)

    if butun > ENG_KATTA_SON:
        raise ValueError("son juda katta")

    sozlar = [MINUS] if manfiy else []
    if surat == 0:
        sozlar.append(sondan_sozga(butun, qisqa=qisqa))
    else:
        if butun or not isinstance(son, Fraction):
            sozlar += [sondan_sozga(butun, qisqa=qisqa), BUTUN]
        sozlar += [_maxraj_sozi(maxraj, qisqa), sondan_sozga(surat, qisqa=qisqa)]
    return " ".join(sozlar)


def kasr_sozdan_songa(matn: str) -> Decimal | Fraction:
    """So‘z bilan yozilgan kasrni songa aylantiradi.

    Maxraj 10, 100, 1000 ... bo‘lsa (yoki "yarim" ishlatilsa) aniq
    ``Decimal`` qaytaradi, aks holda ``Fraction``. Butun son berilsa ham
    ``Decimal`` qaytadi.

    Joriy va yangi lotin yozuvlari tushuniladi.

    Raises:
        TypeError: ``matn`` satr bo‘lmasa.
        ValueError: matn kasr son sifatida to‘g‘ri tuzilmagan bo‘lsa.

    Misollar::

        >>> kasr_sozdan_songa("uch butun o‘ndan besh")
        Decimal('3.5')
        >>> kasr_sozdan_songa("nol butun yuzdan yetti")
        Decimal('0.07')
        >>> kasr_sozdan_songa("to‘rtdan uch")
        Fraction(3, 4)
        >>> kasr_sozdan_songa("ikki yarim")
        Decimal('2.5')
    """
    if not isinstance(matn, str):
        raise TypeError(f"matn satr (str) bo‘lishi kerak, {type(matn).__name__} berildi")
    sozlar = normallashtir(matn).replace("-", " ").split()
    if not sozlar:
        raise ValueError("bo‘sh matn kasr son emas")

    manfiy = sozlar[0] == MINUS
    if manfiy:
        sozlar = sozlar[1:]

    def son(qism: list[str], nima: str) -> int:
        if not qism:
            raise ValueError(f"'{matn}': {nima} yozilmagan")
        if MINUS in qism:
            raise ValueError(f"'{matn}': 'minus' faqat boshida kelishi mumkin")
        return sozdan_songa(" ".join(qism))

    # "ikki yarim" = 2.5, "yarim" = 0.5
    if sozlar and sozlar[-1] == YARIM:
        butun = son(sozlar[:-1], "butun qism") if len(sozlar) > 1 else 0
        natija = Decimal(butun) + Decimal("0.5")
        return -natija if manfiy else natija

    # Butun qism
    if BUTUN in sozlar:
        i = sozlar.index(BUTUN)
        butun = son(sozlar[:i], "butun qism")
        qolgan = sozlar[i + 1 :]
        if not qolgan:
            raise ValueError(f"'{matn}': 'butun' dan keyin kasr qismi yozilmagan")
    else:
        butun, qolgan = None, sozlar

    # Maxraj: "-dan" bilan tugaydigan so‘zgacha
    j = next((k for k, s in enumerate(qolgan) if s.endswith(_DAN) and len(s) > len(_DAN)), None)
    if j is None:
        if butun is not None:
            raise ValueError(f"'{matn}': maxraj ('öndan', 'yuzdan' ...) topilmadi")
        natija = Decimal(son(qolgan, "son"))  # oddiy butun son
        return -natija if manfiy else natija

    maxraj_qism = qolgan[:j] + [qolgan[j][: -len(_DAN)]]
    maxraj = son(maxraj_qism, "maxraj")
    surat = son(qolgan[j + 1 :], "surat")
    if maxraj == 0:
        raise ValueError(f"'{matn}': maxraj nol bo‘lishi mumkin emas")
    if surat >= maxraj:
        raise ValueError(f"'{matn}': surat ({surat}) maxrajdan ({maxraj}) kichik bo‘lishi kerak")
    butun = butun or 0

    xona = len(str(maxraj)) - 1
    if maxraj == 10**xona:
        belgi = "-" if manfiy else ""
        if xona == 0:  # birdan nol
            return Decimal(f"{belgi}{butun}")
        return Decimal(f"{belgi}{butun}.{surat:0{xona}d}")

    natija = Fraction(butun * maxraj + surat, maxraj)
    return -natija if manfiy else natija
