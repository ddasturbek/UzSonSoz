"""1.x versiyadagi nomlar ishlashda davom etishi kerak."""

import pytest

import uzsonsoz


def test_sondan_sozga_eski():
    with pytest.deprecated_call():
        assert uzsonsoz.SondanSozga(335) == "uç yuz öttiz beş"
    with pytest.deprecated_call():
        assert uzsonsoz.SondanSozga("salom") == "salom"


def test_sozdan_songa_eski():
    with pytest.deprecated_call():
        assert uzsonsoz.SozdanSonga("O‘ttiz to‘qqiz MILLION yetti yuz to‘qson olti MING bir YUZ ellik bir") == 39_796_151
    with pytest.deprecated_call():
        assert uzsonsoz.SozdanSonga("Boshqa so‘z") == "Boshqa so‘z"
    with pytest.deprecated_call():
        assert uzsonsoz.SozdanSonga(5) == 5
