"""Matn ichidagi sonlarni topib almashtirish.

* :func:`raqamlarni_sozga` — ``"3 ta olma"`` -> ``"uç ta olma"``
* :func:`sozlarni_raqamga` — ``"uch ta olma"`` -> ``"3 ta olma"``
"""

from __future__ import annotations

import re
import unicodedata
from decimal import Decimal
from fractions import Fraction

from .alifbo import _BELGILAR, normallashtir
from .kasrlar import BUTUN, YARIM, kasr_sondan_sozga, kasr_sozdan_songa
from .sonlar import (
    _BIR_QIYMAT,
    _DARAJA_QIYMAT,
    _ON_QIYMAT,
    ENG_KATTA_SON,
    MINUS,
    NOL,
    YUZ,
    sondan_sozga,
)
from .tartib import _qoshimchasiz, tartib_sondan_sozga, tartib_sozdan_songa

__all__ = ["raqamlarni_sozga", "sozlarni_raqamga"]

# ---------------------------------------------------------------- raqam -> so‘z

_BOSLIQ = " \u00a0\u202f"  # oddiy, bo‘linmas va tor bo‘linmas bo‘shliq
_TARTIB_QOSHIMCHA = r"(?:inchi|nchi|chi|inçi|nçi|çi)"
_HARF = r"[^\W\d_]"

_RAQAM = re.compile(
    rf"""
    (?<![\w.,:/+])                              # oldida harf, raqam yoki ajratgich yo‘q
    (?<!(?<!\d)[-−])                            # COVID-19 emas, lekin 5-10 oralig‘i bo‘lishi mumkin
    (?P<ishora>[-−](?=\d))?                      # manfiy ishora: -5, −5
    (?P<butun>\d{{1,3}}(?:[{_BOSLIQ}]\d{{3}})+(?![{_BOSLIQ}]\d)|\d+)  # 1 000 000 yoki 1000000
    (?:
        (?P<tartib>-{_TARTIB_QOSHIMCHA}?)        # tartib son: 25-uy, 1-chi
        (?:(?<=-)(?={_HARF})|(?!\w))              # keyin harf (25-uy) yoki so‘z oxiri (25-)
      |
        (?:[.,](?P<kasr>\d+))?                   # o‘nli kasr: 2,5 yoki 2.5
        (?![\w:/]|[.,]\d)                        # 30.11.2026, 12:30, A4, 5kg - tegilmaydi
    )
    """,
    re.VERBOSE,
)


def raqamlarni_sozga(matn: str, *, qisqa: bool = True, guruhlash: bool = True) -> str:
    """Matn ichidagi raqamlarni so‘zga almashtiradi.

    * butun sonlar: ``3`` -> ``uç``, ``-5`` -> ``minus beş``
    * o‘nli kasrlar: ``2,5`` / ``2.5`` -> ``ikki butun öndan beş``
    * tartib sonlar: ``25-uy`` -> ``yigirma beşinçi uy``,
      ``1-chi`` -> ``birinçi``
    * oraliqlar: ``5-10`` -> ``beş-ön``
    * xonalar bo‘shliq bilan ajratilgan sonlar: ``1 000 000`` -> ``million``
      (``guruhlash=False`` bo‘lsa ular alohida sonlar deb olinadi)

    Sana, vaqt, versiya kabi yozuvlar (``30.11.2026``, ``12:30``, ``1.2.3``),
    harfga yopishgan raqamlar (``A4``, ``5kg``), nol bilan boshlanuvchi
    raqamlar (``007``) va juda katta sonlar o‘zgarishsiz qoladi.

    So‘zlar yangi lotin yozuvida chiqadi; matnning qolgan qismi o‘zgarmaydi.

    Misollar::

        >>> raqamlarni_sozga("Bozordan 3 ta olma va 2,5 kg un oldim.")
        'Bozordan uç ta olma va ikki butun öndan beş kg un oldim.'
        >>> raqamlarni_sozga("Men 25-uyda, 3-qavatda yashayman.")
        'Men yigirma beşinçi uyda, uçinçi qavatda yashayman.'
    """
    if not isinstance(matn, str):
        raise TypeError(f"matn satr (str) bo‘lishi kerak, {type(matn).__name__} berildi")

    himoya = [t.span() for t in _TELEFON.finditer(matn)]

    def almashtir(m: re.Match[str]) -> str:
        asl = m.group(0)
        if any(b <= m.start() < o for b, o in himoya):
            return asl
        natija = _almashtir(m)
        if natija != asl and _gap_boshimi(matn, m.start()):
            natija = natija[:1].upper() + natija[1:]
        return natija

    def _almashtir(m: re.Match[str]) -> str:
        asl = m.group(0)
        butun_matn = m.group("butun")
        if not guruhlash and any(b in butun_matn for b in _BOSLIQ):
            # guruhlash o‘chirilgan: har bir guruhni alohida almashtiramiz
            return asl[: m.start("butun") - m.start()] + re.sub(
                r"\d+", lambda g: _butun_soz(g.group(0), qisqa) or g.group(0), butun_matn
            ) + asl[m.end("butun") - m.start() :]
        butun_raqam = re.sub(f"[{_BOSLIQ}]", "", butun_matn)
        if len(butun_raqam) > 1 and butun_raqam[0] == "0":
            return asl  # 007, 0123 - kod yoki raqam, son emas
        son = int(butun_raqam)
        if son > ENG_KATTA_SON:
            return asl

        if m.group("tartib") is not None:
            if m.group("ishora"):
                return asl
            soz = tartib_sondan_sozga(son, qisqa=qisqa)
            keyingi = matn[m.end() : m.end() + 1]
            return soz + (" " if keyingi and re.match(_HARF, keyingi) else "")

        ishora = "-" if m.group("ishora") else ""
        if m.group("kasr") is not None:
            return kasr_sondan_sozga(Decimal(f"{ishora}{son}.{m.group('kasr')}"), qisqa=qisqa)
        return sondan_sozga(-son if ishora else son, qisqa=qisqa)

    return _RAQAM.sub(almashtir, matn)


# +998 90 123 45 67, (90) 123-45-67, 90 123-45-67 - telefon raqamlari tegilmaydi
_TELEFON = re.compile(
    r"(?<!\w)(?:\+\d[\d \u00a0()\-]{6,}\d"
    r"|(?:\(\d{2,3}\)|\d{2,3})[ \u00a0-]?\d{3}[ \u00a0-]\d{2}[ \u00a0-]\d{2})(?!\w)"
)


def _gap_boshimi(matn: str, joy: int) -> bool:
    """``joy`` gap boshidami (matn boshi yoki . ! ? dan keyin)."""
    oldingi = matn[:joy].rstrip()
    return oldingi == "" or (oldingi[-1] in ".!?…" and joy > len(oldingi))


def _butun_soz(raqam: str, qisqa: bool) -> str | None:
    if len(raqam) > 1 and raqam[0] == "0":
        return None
    son = int(raqam)
    return sondan_sozga(son, qisqa=qisqa) if son <= ENG_KATTA_SON else None


# ---------------------------------------------------------------- so‘z -> raqam

_SOZ = re.compile(rf"{_HARF}+(?:[{_BELGILAR}]{_HARF}*)*")

_ASOSIY = frozenset(_BIR_QIYMAT) | frozenset(_ON_QIYMAT) | frozenset(_DARAJA_QIYMAT) | {YUZ, NOL}
# Yolg‘iz kelganda boshqa ma’noga ham ega so‘zlar: "bir kuni", "yuz" (chehra), "ming afsus", "yarim yo‘l"
_NOANIQ = frozenset({"bir", "yuz", "ming", "yarim"})


# Tartib son "25-" ko‘rinishida keyingi so‘zga qo‘shib yoziladi (25-uy), lekin
# bog‘lovchi va fe’llarga emas: "birinchi va ikkinchi" -> "1- va 2-".
_YOPISHMAYDI = frozenset(
    {"va", "hamda", "yoki", "yo", "ham", "esa", "lekin", "ammo", "biroq", "balki", "bilan", "edi", "emas"}
)
_YOPISHMAYDI_BOSHI = ("böl",)  # böldi, bölib, bölgan ...


def _yopishadimi(soz: str) -> bool:
    soz = normallashtir(soz)
    return soz not in _YOPISHMAYDI and not soz.startswith(_YOPISHMAYDI_BOSHI)


def _son_sozimi(soz: str) -> bool:
    if soz in _ASOSIY or soz in (MINUS, BUTUN, YARIM):
        return True
    if soz.endswith("dan") and soz[:-3] in _ASOSIY:
        return True
    return _qoshimchasiz(soz) is not None


def _qiymat(sozlar: list[str]) -> int | Decimal | Fraction | str | None:
    """Iboraning son qiymati; tartib son ``"25-"`` satri sifatida qaytadi."""
    ibora = " ".join(sozlar)
    if _qoshimchasiz(sozlar[-1]) is not None:
        try:
            return tartib_sozdan_songa(ibora, chiziqcha=True)
        except ValueError:
            return None
    try:
        natija = kasr_sozdan_songa(ibora)
    except ValueError:
        return None
    if isinstance(natija, Decimal) and not ({BUTUN, YARIM} & set(sozlar)) and not any(s.endswith("dan") for s in sozlar):
        return int(natija)
    return natija


def _raqam_yozuvi(qiymat: int | Decimal | Fraction, onli_belgi: str) -> str:
    if isinstance(qiymat, Fraction):
        butun, qoldiq = divmod(abs(qiymat.numerator), qiymat.denominator)
        ishora = "-" if qiymat < 0 else ""
        if butun:
            return f"{ishora}{butun} {qoldiq}/{qiymat.denominator}"
        return f"{ishora}{qoldiq}/{qiymat.denominator}"
    return str(qiymat).replace(".", onli_belgi)


def sozlarni_raqamga(matn: str, *, ehtiyotkor: bool = True, onli_belgi: str = ",") -> str:
    """Matn ichida so‘z bilan yozilgan sonlarni raqamga almashtiradi.

    * butun sonlar: ``uch yuz besh`` -> ``305``
    * kasrlar: ``ikki butun o‘ndan besh`` -> ``2,5``, ``to‘rtdan uch`` -> ``3/4``
    * tartib sonlar: ``yigirma beshinchi uy`` -> ``25-uy``

    Joriy va yangi lotin yozuvlari tushuniladi; matnning qolgan qismi
    o‘zgarmaydi.

    Args:
        ehtiyotkor: ``True`` (standart) bo‘lsa, yolg‘iz kelgan va boshqa
            ma’noga ham ega so‘zlar — ``bir`` ("bir kuni"), ``yuz`` (chehra),
            ``ming``, ``yarim`` — almashtirilmaydi. ``bir ming``, ``yuz bir``
            kabi iboralar baribir almashtiriladi.
        onli_belgi: o‘nli kasr ajratgichi, o‘zbek imlosida ``","``.

    Misollar::

        >>> sozlarni_raqamga("Bozordan uch ta olma va ikki yarim kg un oldim.")
        'Bozordan 3 ta olma va 2,5 kg un oldim.'
        >>> sozlarni_raqamga("Yigirma beshinchi uyda bir kuni")
        '25-uyda bir kuni'
    """
    if not isinstance(matn, str):
        raise TypeError(f"matn satr (str) bo‘lishi kerak, {type(matn).__name__} berildi")
    matn = unicodedata.normalize("NFC", matn)

    sozlar = list(_SOZ.finditer(matn))
    normal = [normallashtir(m.group(0)) for m in sozlar]
    natija: list[str] = []
    oxirgi = 0  # matnning qaysi joyigacha natijaga yozildi
    i = 0
    while i < len(sozlar):
        if not _son_sozimi(normal[i]):
            i += 1
            continue
        # i dan boshlab faqat bo‘shliq bilan ajratilgan son so‘zlari ketma-ketligi
        j = i + 1
        while (
            j < len(sozlar)
            and _son_sozimi(normal[j])
            and matn[sozlar[j - 1].end() : sozlar[j].start()].isspace()
        ):
            j += 1
        # eng uzun to‘g‘ri iborani topamiz
        for k in range(j, i, -1):
            qiymat = _qiymat(normal[i:k])
            if qiymat is None:
                continue
            if ehtiyotkor and k - i == 1 and normal[i] in _NOANIQ:
                qiymat = None
            break
        else:
            qiymat = None
        if qiymat is None:
            i += 1
            continue

        boshi, oxiri = sozlar[i].start(), sozlar[k - 1].end()
        if isinstance(qiymat, str):  # tartib son: "25-"; keyingi so‘zga qo‘shib yoziladi
            keyingi = re.match(r"[ \t\u00a0]+(?=[^\W\d_])", matn[oxiri:])
            if keyingi and k < len(sozlar) and _yopishadimi(sozlar[k].group(0)):
                oxiri += keyingi.end()
            yozuv = qiymat
        else:
            yozuv = _raqam_yozuvi(qiymat, onli_belgi)
        natija += [matn[oxirgi:boshi], yozuv]
        oxirgi = oxiri
        i = k
    natija.append(matn[oxirgi:])
    return "".join(natija)
