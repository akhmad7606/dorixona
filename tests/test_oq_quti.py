"""Oq quti: kirish() va sot() funksiyalarining barcha tarmoqlari."""
import pytest

from auth import BLOK_SONIYA, kirish, royxatdan_otkaz
from db import ulan
from ombor import dori_qosh
from sotuv import sot


@pytest.fixture
def db():
    baza = ulan()
    royxatdan_otkaz(baza, "ali", "Parol123!")
    dori_qosh(baza, "Analgin", 3000, 5, "2027-12-31")
    return baza


def test_qisqa_parol(db):
    with pytest.raises(ValueError):
        royxatdan_otkaz(db, "vali", "123")


def test_nomalum_login(db):
    assert kirish(db, "yoq", "Parol123!") is False


def test_togri_va_xato_parol(db):
    assert kirish(db, "ali", "Parol123!") is True
    assert kirish(db, "ali", "xato-parol") is False


def test_bloklash_va_ochilish(db):
    for _ in range(5):
        kirish(db, "ali", "xato-parol", hozir=1000)
    assert kirish(db, "ali", "Parol123!", hozir=1001) is False
    assert kirish(db, "ali", "Parol123!", hozir=1000 + BLOK_SONIYA) is True


def test_dori_topilmadi(db):
    with pytest.raises(ValueError, match="topilmadi"):
        sot(db, "ali", 99, 1)


def test_qoldiq_yetmaydi(db):
    with pytest.raises(ValueError, match="yetarli"):
        sot(db, "ali", 1, 6)
