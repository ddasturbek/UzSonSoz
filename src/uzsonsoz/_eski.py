"""1.x versiyadagi funksiya nomlari (orqaga moslik uchun).

Bu nomlar 3.0 versiyada olib tashlanadi. Ularning o‘rniga
:func:`uzsonsoz.sondan_sozga` va :func:`uzsonsoz.sozdan_songa` dan foydalaning.
"""

from __future__ import annotations

import warnings
from typing import Any

from .sonlar import sondan_sozga, sozdan_songa


def _ogohlantir(eski: str, yangi: str) -> None:
    warnings.warn(
        f"{eski}() eskirgan va 3.0 versiyada olib tashlanadi, uning o‘rniga {yangi}() dan foydalaning",
        DeprecationWarning,
        stacklevel=3,
    )


def SondanSozga(n: Any) -> Any:  # noqa: N802
    """Eskirgan: :func:`sondan_sozga` dan foydalaning.

    1.x dagidek, butun son bo‘lmagan qiymat o‘zgarishsiz qaytariladi.
    """
    _ogohlantir("SondanSozga", "sondan_sozga")
    try:
        return sondan_sozga(n)
    except TypeError:
        return n


def SozdanSonga(s: Any) -> Any:  # noqa: N802
    """Eskirgan: :func:`sozdan_songa` dan foydalaning.

    1.x dagidek, son bo‘lmagan matn (yoki satr bo‘lmagan qiymat) o‘zgarishsiz
    qaytariladi.
    """
    _ogohlantir("SozdanSonga", "sozdan_songa")
    try:
        return sozdan_songa(s)
    except (TypeError, ValueError):
        return s
