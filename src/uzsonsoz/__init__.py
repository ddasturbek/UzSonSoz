"""uzsonsoz — o‘zbek tilida sonlarni so‘zga va so‘zlarni songa aylantirish.

    >>> import uzsonsoz
    >>> uzsonsoz.sondan_sozga(2026)
    'ikki ming yigirma olti'
    >>> uzsonsoz.sozdan_songa("to‘qqiz yuz o‘ttiz besh")
    935
"""

from ._eski import SondanSozga, SozdanSonga
from .alifbo import normallashtir, yangi_lotinga
from .sonlar import ENG_KATTA_SON, sondan_sozga, sozdan_songa

__version__ = "2.0.0.dev0"

__all__ = [
    "ENG_KATTA_SON",
    "normallashtir",
    "sondan_sozga",
    "sozdan_songa",
    "yangi_lotinga",
    # eskirgan nomlar
    "SondanSozga",
    "SozdanSonga",
]
