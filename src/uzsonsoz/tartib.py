"""Tartib sonlar: birinçi, ikkinçi, yigirma beşinçi ..."""

from __future__ import annotations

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


def tartib_sondan_sozga(son: int, *, qisqa: bool = True) -> str:
    """Manfiy bo‘lmagan butun sonni tartib son so‘ziga aylantiradi.

    Raises:
        TypeError: ``son`` butun son bo‘lmasa.
        ValueError: ``son`` manfiy yoki juda katta bo‘lsa.

    Misollar::

        >>> tartib_sondan_sozga(1)
        'birinçi'
        >>> tartib_sondan_sozga(20)
        'yigirmançi'
        >>> tartib_sondan_sozga(1991)
        'ming töqqiz yuz töqson birinçi'
    """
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


def tartib_sozdan_songa(matn: str) -> int:
    """Tartib son so‘zini butun songa aylantiradi.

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
    return sozdan_songa(" ".join(sozlar))
