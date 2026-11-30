import pytest

from uzsonsoz import normallashtir, yangi_lotinga


@pytest.mark.parametrize(
    ("joriy", "yangi"),
    [
        ("o‘zbek", "özbek"),
        ("O‘zbekiston", "Özbekiston"),
        ("G‘ijduvon", "Ğijduvon"),
        ("tog‘", "toğ"),
        ("shahar", "şahar"),
        ("Shahar", "Şahar"),
        ("SHAHAR", "ŞAHAR"),
        ("choy", "çoy"),
        ("CHOY", "ÇOY"),
        ("oʻgʻil", "öğil"),
        ("o'g'il", "öğil"),
        ("ma’no", "ma’no"),  # tutuq belgisi o‘zgarmaydi
        ("özbek", "özbek"),  # allaqachon yangi lotin
    ],
)
def test_yangi_lotinga(joriy, yangi):
    assert yangi_lotinga(joriy) == yangi


def test_normallashtir():
    assert normallashtir("  O'TTIZ \t Besh\n") == "öttiz beş"
