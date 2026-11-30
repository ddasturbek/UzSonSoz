"""O‘zbek lotin yozuvining ikki ko‘rinishini bir xil shaklga keltirish.

Kutubxona ichida hamma matn **yangi lotin** yozuviga (ö, ğ, ş, ç) keltirilib
ishlanadi. Shu sababli kiritilgan matn joriy lotin (o‘, g‘, sh, ch) yoki yangi
lotin yozuvida bo‘lishidan qat’i nazar bir xil tushuniladi.
"""

from __future__ import annotations

import re
import unicodedata

__all__ = ["normallashtir", "yangi_lotinga"]

# o‘ va g‘ harflaridagi belgining amalda uchraydigan barcha ko‘rinishlari:
# ' ` ´ ʻ ʼ ʹ ‘ ’ ′
_BELGILAR = "'`´ʻʼʹ‘’′"

_O_BELGI = re.compile(f"([oO])[{_BELGILAR}]")
_G_BELGI = re.compile(f"([gG])[{_BELGILAR}]")

_KICHIK = {"o": "ö", "g": "ğ"}
_KATTA = {"O": "Ö", "G": "Ğ"}


def _belgili_harf(m: re.Match[str]) -> str:
    harf = m.group(1)
    return _KATTA[harf] if harf.isupper() else _KICHIK[harf]


def yangi_lotinga(matn: str) -> str:
    """Joriy lotin yozuvidagi matnni yangi lotin yozuviga o‘giradi.

    Harflarning katta-kichikligi saqlanadi::

        >>> yangi_lotinga("To‘qqiz Ming Uch")
        'Töqqiz Ming Uç'
        >>> yangi_lotinga("SHANBA")
        'ŞANBA'

    Eslatma: tutuq belgisi bilan ajratilgan ``s’h`` (masalan, *Is’hoq*)
    ``ş`` ga aylantirilmaydi.
    """
    matn = unicodedata.normalize("NFC", matn)
    matn = _O_BELGI.sub(_belgili_harf, matn)
    matn = _G_BELGI.sub(_belgili_harf, matn)
    for joriy, yangi in (("SH", "Ş"), ("Sh", "Ş"), ("sH", "ş"), ("sh", "ş"),
                         ("CH", "Ç"), ("Ch", "Ç"), ("cH", "ç"), ("ch", "ç")):
        matn = matn.replace(joriy, yangi)
    return matn


def normallashtir(matn: str) -> str:
    """Matnni solishtirish uchun yagona shaklga keltiradi.

    Yangi lotinga o‘giradi, kichik harfga o‘tkazadi va ortiqcha bo‘shliqlarni
    olib tashlaydi::

        >>> normallashtir("  O'TTIZ   Besh ")
        'öttiz beş'
    """
    matn = yangi_lotinga(matn).lower()
    return " ".join(matn.split())
