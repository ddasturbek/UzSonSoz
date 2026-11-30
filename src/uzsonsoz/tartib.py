"""Tartib sonlar: birinçi, ikkinçi, yigirma beşinçi ..."""

from __future__ import annotations

import re
from typing import Literal, overload

from .alifbo import normallashtir
from .sonlar import _tekshir_butun, sondan_sozga, sozdan_songa

__all__ = ["tartib_sondan_sozga", "tartib_sozdan_songa"]

_UNLILAR = frozenset("aeiouö")
# Unli bilan boshlanuvchi qo‘shimchadan oldin k -> g: ellik -> elliginçi
_TOVUSH_OZGARISHI = {"ellik": "ellig"}


def _tartib_qoshimcha(soz: str) -> str:
    """So‘zga tartib son qo‘shimchasini qo‘shadi: unlidan keyin -nçi, undoshdan keyin -inçi."""
    if soz[-1] in _UNLILAR:
        return soz + "nçi"
    return _TOVUSH_OZGARISHI.get(soz, soz) + "inçi"


_CHIZIQCHALI = re.compile(r"\s*(\d+)\s*-\s*")


def tartib_sondan_sozga(son: int | str, *, qisqa: bool = True) -> str:
    """Tartib sonni so‘zga aylantiradi.

    ``son`` butun son (``25``) yoki o‘zbek imlosidagi chiziqchali yozuv
    (``"25-"``) bo‘lishi mumkin. Chiziqchasiz satr (``"25"``) qabul qilinmaydi,
    chunki u tartib son ekani ko‘rinmaydi.

    Raises:
        TypeError: ``son`` butun son yoki satr bo‘lmasa.
        ValueError: ``son`` manfiy, juda katta yoki ``"25-"`` shaklida bo‘lmasa.

    Misollar::

        >>> tartib_sondan_sozga(1)
        'birinçi'
        >>> tartib_sondan_sozga("20-")
        'yigirmançi'
        >>> tartib_sondan_sozga(1991)
        'ming töqqiz yuz töqson birinçi'
    """
    if isinstance(son, str):
        m = _CHIZIQCHALI.fullmatch(son)
        if m is None:
            raise ValueError(f"'{son}': tartib son '25-' shaklida yozilishi kerak")
        son = int(m.group(1))
    son = _tekshir_butun(son)
    if son < 0:
        raise ValueError("tartib son manfiy bo‘lmaydi")
    sozlar = sondan_sozga(son, qisqa=qisqa).split()
    sozlar[-1] = _tartib_qoshimcha(sozlar[-1])
    return " ".join(sozlar)


_ASLIGA = {ozgargan: asl for asl, ozgargan in _TOVUSH_OZGARISHI.items()}


def _qoshimchasiz(soz: str) -> str | None:
    """``birinçi`` -> ``bir``; tartib son so‘zi bo‘lmasa ``None``."""
    if soz == "ellikinçi":  # keng tarqalgan xato yozuvni ham tushunamiz
        return "ellik"
    for qoshimcha in ("inçi", "nçi"):
        if soz.endswith(qoshimcha) and len(soz) > len(qoshimcha):
            asos = soz[: -len(qoshimcha)]
            asos = _ASLIGA.get(asos, asos)
            try:
                sozdan_songa(asos)
            except ValueError:
                continue
            if _tartib_qoshimcha(asos) == soz:
                return asos
    return None


@overload
def tartib_sozdan_songa(matn: str, *, chiziqcha: Literal[False] = ...) -> int: ...
@overload
def tartib_sozdan_songa(matn: str, *, chiziqcha: Literal[True]) -> str: ...
@overload
def tartib_sozdan_songa(matn: str, *, chiziqcha: bool) -> int | str: ...


def tartib_sozdan_songa(matn: str, *, chiziqcha: bool = False) -> int | str:
    """Tartib son so‘zini songa aylantiradi.

    Standart holatda hisob-kitob uchun qulay ``int`` qaytaradi.
    ``chiziqcha=True`` bo‘lsa o‘zbek imlosidagi ``"25-"`` yozuvini qaytaradi.

    Joriy lotin (``birinchi``, ``to‘qqizinchi``) va yangi lotin (``birinçi``,
    ``töqqizinçi``) yozuvlari tushuniladi.

    Raises:
        TypeError: ``matn`` satr bo‘lmasa.
        ValueError: matn tartib son bo‘lmasa.

    Misollar::

        >>> tartib_sozdan_songa("Yigirma beshinchi")
        25
        >>> tartib_sozdan_songa("yuzinçi")
        100
        >>> tartib_sozdan_songa("to‘qqizinchi", chiziqcha=True)
        '9-'
    """
    if not isinstance(matn, str):
        raise TypeError(f"matn satr (str) bo‘lishi kerak, {type(matn).__name__} berildi")
    sozlar = normallashtir(matn).replace("-", " ").split()
    if not sozlar:
        raise ValueError("bo‘sh matn tartib son emas")
    asos = _qoshimchasiz(sozlar[-1])
    if asos is None:
        raise ValueError(f"'{matn}' tartib son emas")
    sozlar[-1] = asos
    if sozlar[0] == "minus":
        raise ValueError("tartib son manfiy bo‘lmaydi")
    son = sozdan_songa(" ".join(sozlar))
    return f"{son}-" if chiziqcha else son
