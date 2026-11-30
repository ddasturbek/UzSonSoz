# uzsonsoz

[![PyPI](https://img.shields.io/pypi/v/uzsonsoz?color=0a7bbb)](https://pypi.org/project/uzsonsoz/)
[![Python](https://img.shields.io/pypi/pyversions/uzsonsoz)](https://pypi.org/project/uzsonsoz/)
[![Testlar](https://github.com/ddasturbek/uzsonsoz/actions/workflows/test.yml/badge.svg)](https://github.com/ddasturbek/uzsonsoz/actions/workflows/test.yml)
[![Litsenziya: MIT](https://img.shields.io/badge/litsenziya-MIT-green)](LICENSE)

**Özbek tilida sonlarni sözga, sözlarni esa songa aylantiruvçi Python kutubxonasi.**

Butun, manfiy, tartib va kasr sonlar bilan, şuningdek matn içidagi sonlar bilan işlaydi. Joriy lotin (o‘, g‘, sh, ch) va yangi lotin (ö, ğ, ş, ç) yozuvlarini birdek tuşunadi.

```python
>>> import uzsonsoz as uss

>>> uss.sondan_sozga(2026)
'ikki ming yigirma olti'

>>> uss.sozdan_songa("töqqiz yuz öttiz beş")
935

>>> uss.raqamlarni_sozga("Bozordan 3 ta olma va 2,5 kg un oldim.")
'Bozordan uç ta olma va ikki butun öndan beş kg un oldim.'

```

## Imkoniyatlar

- 🔁 **Ikki tomonga:** son → söz va söz → son.
- 🔤 **Ikki lotin yozuvi:** kirişda joriy va yangi lotin, apostrofning barça körinişlari (`'` `` ` `` `‘` `’` `ʻ` `ʼ`) tuşuniladi, katta-kiçik harf farqlanmaydi. Çiqişda yangi lotin.
- 🔢 **Katta sonlar:** minus 10²¹ dan 10²¹ gaça (kvintillion).
- 🥇 **Tartib sonlar:** birinçi, yigirmançi, elliginçi va `25-` yozuvi.
- ➗ **Kasr sonlar:** önli kasr (`Decimal`) va oddiy kasr (`Fraction`).
- 📝 **Matn içida:** raqamlarni sözga va sözlarni raqamga almaştiradi. Sana, vaqt, telefon raqamlariga tegmaydi.
- 📦 **Yengil:** boşqa kutubxonalarga boğliq emas, töliq type hint bilan, Python 3.10+.

## Örnatiş

```bash
pip install uzsonsoz
```

## Foydalaniş

### Butun sonlar

```python
>>> uss.sondan_sozga(2026)
'ikki ming yigirma olti'
>>> uss.sondan_sozga(-1_250_000)
'minus million ikki yuz ellik ming'
>>> uss.sondan_sozga(100)
'yuz'
>>> uss.sondan_sozga(100, qisqa=False)    # "bir" tuşirib qoldirilmaydi
'bir yuz'

>>> uss.sozdan_songa("töqqiz yuz öttiz beş")     # yangi lotin
935
>>> uss.sozdan_songa("to‘qqiz yuz o‘ttiz besh")  # joriy lotin
935
>>> uss.sozdan_songa("Uch Ming Olti Yuz Qirq Yetti")
3647
>>> uss.sozdan_songa("minus yigirma")
-20

```

### Tartib sonlar

Özbek imlosida arab raqamidan keyingi çiziqça tartib son qöşimçasini bildiradi: `25-uy` — *yigirma beşinçi uy*. Kutubxona bu yozuvni ham tuşunadi.

```python
>>> uss.tartib_sondan_sozga(1)
'birinçi'
>>> uss.tartib_sondan_sozga(50)
'elliginçi'
>>> uss.tartib_sondan_sozga("2026-")
'ikki ming yigirma oltinçi'

>>> uss.tartib_sozdan_songa("yigirma beşinçi")
25
>>> uss.tartib_sozdan_songa("yigirma beşinçi", chiziqcha=True)
'25-'

```

### Kasr sonlar

```python
>>> from fractions import Fraction

>>> uss.kasr_sondan_sozga(3.5)
'uç butun öndan beş'
>>> uss.kasr_sondan_sozga("0,07")             # vergul ham, nuqta ham bölişi mumkin
'nol butun yuzdan yetti'
>>> uss.kasr_sondan_sozga(Fraction(3, 4))
'törtdan uç'
>>> uss.kasr_sondan_sozga(Fraction(7, 3))
'ikki butun uçdan bir'

>>> uss.kasr_sozdan_songa("uç butun öndan beş")
Decimal('3.5')
>>> uss.kasr_sozdan_songa("törtdan uç")
Fraction(3, 4)
>>> uss.kasr_sozdan_songa("ikki yarim")
Decimal('2.5')

```

> 💡 Maxraj 10, 100, 1000 … bölsa natija aniq `Decimal`, aks holda `Fraction` böladi. `float` aniq emas (`0.1 + 0.2` Python'da `0.30000000000000004` ga teng), şuning uçun aniq natija kerak bölsa `Decimal` yoki `"3,14"` satrini bering.

### Matn içidagi sonlar

```python
>>> uss.raqamlarni_sozga("Men 25-uyda, 3-qavatda yaşayman.")
'Men yigirma beşinçi uyda, uçinçi qavatda yaşayman.'
>>> uss.raqamlarni_sozga("Uçraşuv 30.11.2026, soat 12:30 da.")   # sana va vaqtga tegilmaydi
'Uçraşuv 30.11.2026, soat 12:30 da.'

>>> uss.sozlarni_raqamga("Yigirma beşinçi uyda bir kuni")
'25-uyda bir kuni'
>>> uss.sozlarni_raqamga("ikki yarim kg un va törtdan uç qismi")
'2,5 kg un va 3/4 qismi'

```

`raqamlarni_sozga()` nimalarni almaştiradi:

| Matnda | Natija |
|---|---|
| `3`, `-5`, `−12` | uç, minus beş, minus ön ikki |
| `2,5`, `2.5` | ikki butun öndan beş |
| `25-uy`, `1-chi`, `2026-yil` | yigirma beşinçi uy, birinçi, ikki ming yigirma oltinçi yil |
| `5-10 kişi` | beş-ön kişi |
| `1 000 000` | million |

Tegilmaydiganlari: `30.11.2026`, `12:30`, `1.2.3`, `+998 90 123 45 67`, `COVID-19`, `A4`, `5kg`, `007`.

**Ehtiyotkor rejim.** `bir`, `yuz`, `ming`, `yarim` sözlari yolğiz kelganda boşqa ma’noga ham ega (*bir kuni*, *uning yuzi*, *ming afsus*), şuning uçun `sozlarni_raqamga()` ularni standart holatda almaştirmaydi. Ular ibora içida kelsa (*yuz bir*, *bir yarim soat*) almaştiriladi. Hammasini almaştiriş uçun:

```python
>>> uss.sozlarni_raqamga("bir kuni yuz kişi", ehtiyotkor=False)
'1 kuni 100 kişi'

```

### Matnni yangi lotinga ötkaziş

```python
>>> uss.yangi_lotinga("O‘zbekiston, Shahrisabz, choy, tog‘")
'Özbekiston, Şahrisabz, çoy, toğ'

```

## Funksiyalar

| Funksiya | Vazifasi |
|---|---|
| `sondan_sozga(son, *, qisqa=True)` | butun son → söz |
| `sozdan_songa(matn)` | söz → butun son |
| `tartib_sondan_sozga(son, *, qisqa=True)` | `25` yoki `"25-"` → tartib son sözi |
| `tartib_sozdan_songa(matn, *, chiziqcha=False)` | tartib son sözi → `25` yoki `"25-"` |
| `kasr_sondan_sozga(son, *, qisqa=True)` | `Decimal` / `float` / `"3,14"` / `Fraction` → söz |
| `kasr_sozdan_songa(matn)` | söz → `Decimal` yoki `Fraction` |
| `raqamlarni_sozga(matn, *, qisqa=True, guruhlash=True)` | matndagi raqamlar → söz |
| `sozlarni_raqamga(matn, *, ehtiyotkor=True, onli_belgi=",")` | matndagi son sözlari → raqam |
| `yangi_lotinga(matn)` | joriy lotin → yangi lotin |
| `normallashtir(matn)` | yangi lotin, kiçik harf, ortiqça böşliqlarsiz |

Notöğri qiymat berilganda funksiyalar aniq xato beradi: tur notöğri bölsa `TypeError`, qiymat notöğri bölsa (masalan, `"salom"` son emas) `ValueError`.

## 1.x versiyadan ötiş

2.0 versiyada kutubxona qaytadan yozildi. Asosiy özgarişlar:

| 1.x | 2.0 |
|---|---|
| `pip install UZSonSoz` | `pip install uzsonsoz` (eskisi ham işlayveradi) |
| `import UzSonSoz` | `import uzsonsoz` |
| `SondanSozga(n)` | `sondan_sozga(n)` |
| `SozdanSonga(s)` | `sozdan_songa(s)` |
| `100` → `"bir yuz"` | `100` → `"yuz"` (`qisqa=False` bilan `"bir yuz"`) |
| Çiqiş joriy lotinda: `"to‘rt"` | Çiqiş yangi lotinda: `"tört"` |
| Notöğri qiymat özgarişsiz qaytardi | `TypeError` / `ValueError` |

Eski `SondanSozga` va `SozdanSonga` nomlari `DeprecationWarning` bilan işlaşda davom etadi va 3.0 versiyada olib taşlanadi.

Barça özgarişlar: [CHANGELOG.md](CHANGELOG.md).

## Işlab çiqiş

```bash
git clone https://github.com/ddasturbek/uzsonsoz.git
cd uzsonsoz
pip install -e . pytest
pytest
```

Xato topsangiz yoki taklifingiz bölsa, [issue oçing](https://github.com/ddasturbek/uzsonsoz/issues).

## Litsenziya

[MIT](LICENSE) © Sobirov Oğabek ([Dasturbek](https://github.com/ddasturbek))
