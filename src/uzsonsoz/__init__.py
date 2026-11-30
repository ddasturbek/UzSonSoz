"""uzsonsoz — o‘zbek tilida sonlarni so‘zga va so‘zlarni songa aylantirish.

    >>> import uzsonsoz
    >>> uzsonsoz.sondan_sozga(2026)
    'ikki ming yigirma olti'
    >>> uzsonsoz.sozdan_songa("to‘qqiz yuz o‘ttiz besh")
    935
"""

from ._eski import SondanSozga, SozdanSonga
from .alifbo import normallashtir, yangi_lotinga
from .kasrlar import kasr_sondan_sozga, kasr_sozdan_songa
from .matn import raqamlarni_sozga, sozlarni_raqamga
from .sonlar import ENG_KATTA_SON, sondan_sozga, sozdan_songa
from .tartib import tartib_sondan_sozga, tartib_sozdan_songa

__version__ = "2.0.0.dev0"

__all__ = [
    "ENG_KATTA_SON",
    "kasr_sondan_sozga",
    "kasr_sozdan_songa",
    "normallashtir",
    "raqamlarni_sozga",
    "sondan_sozga",
    "sozdan_songa",
    "sozlarni_raqamga",
    "tartib_sondan_sozga",
    "tartib_sozdan_songa",
    "yangi_lotinga",
    # eskirgan nomlar
    "SondanSozga",
    "SozdanSonga",
]
