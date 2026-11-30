# Özgarişlar tarixi

Format [Keep a Changelog](https://keepachangelog.com/) asosida, versiyalar [Semantic Versioning](https://semver.org/) qoidasiga mos.

## [2.0.0] — 2026

Kutubxona qaytadan yozildi.

### Qöşildi

- **Yangi lotin yozuvi:** çiqiş yangi lotinda (ö, ğ, ş, ç), kirişda joriy va yangi lotin, apostrofning barça körinişlari tuşuniladi.
- **Tartib sonlar:** `tartib_sondan_sozga()`, `tartib_sozdan_songa()`; `"25-"` yozuvi.
- **Kasr sonlar:** `kasr_sondan_sozga()`, `kasr_sozdan_songa()` — önli (`Decimal`) va oddiy (`Fraction`) kasrlar, `"ikki yarim"`.
- **Matn içidagi sonlar:** `raqamlarni_sozga()`, `sozlarni_raqamga()`.
- `yangi_lotinga()` va `normallashtir()` yordamçi funksiyalari.
- Manfiy sonlar (`minus`) va trillion, kvadrillion, kvintillion.
- Type hint'lar (`py.typed`), 350 dan ortiq test, GitHub Actions orqali avtomatik tekşiriş va PyPI'ga nashr.

### Özgardi

- PyPI'dagi nom: `UZSonSoz` → `uzsonsoz`. Import: `import UzSonSoz` → `import uzsonsoz`.
- Funksiya nomlari: `SondanSozga` → `sondan_sozga`, `SozdanSonga` → `sozdan_songa`.
- `100` → `"yuz"`, `1000` → `"ming"` (avval `"bir yuz"`, `"bir ming"`). Eski körinişi: `qisqa=False`.
- Notöğri qiymatda funksiya uni özgarişsiz qaytarmaydi, `TypeError` yoki `ValueError` beradi.
- Litsenziya: MIT (avval LICENSE fayli Apache 2.0, `setup.py` esa MIT deb körsatar edi).
- Minimal Python versiyasi: 3.10.

### Tuzatildi

- `SozdanSonga()` har qanday son sözida `TypeError` berar edi.
- `"nol"`, yolğiz `"yuz"` va `"ming"` songa aylanmas edi.
- 10¹² va undan katta sonlarda `IndexError`.
- Manfiy sonlar uçun böş satr qaytar edi.
- `True` / `False` son sifatida qabul qilinar edi.

### Eskirdi

- `SondanSozga()` va `SozdanSonga()` — `DeprecationWarning` beradi, 3.0 versiyada olib taşlanadi.

## [1.0] — 2025

- Birinçi versiya.

[2.0.0]: https://github.com/ddasturbek/uzsonsoz/releases/tag/v2.0.0
