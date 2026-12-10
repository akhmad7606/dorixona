"""Qora quti: bitta sotuvdagi miqdor (1-100) va boshqa kirishlar."""
import pytest

from db import ulan
from ombor import dori_qosh, qidir
from sotuv import sot


@pytest.fixture
def db():
    baza = ulan()
    dori_qosh(baza, "Paratsetamol", 5000, 500, "2027-12-31")
    dori_qosh(baza, "Eski sirop", 12000, 10, "2025-01-01")
    return baza


@pytest.mark.parametrize("miqdor", [1, 2, 50, 99, 100])
def test_ruxsat_etilgan_miqdor(db, miqdor):
    assert sot(db, "ali", 1, miqdor) == 5000 * miqdor


@pytest.mark.parametrize("miqdor", [-5, 0, 101, 2.5, "10"])
def test_notogri_miqdor(db, miqdor):
    with pytest.raises(ValueError):
        sot(db, "ali", 1, miqdor)


def test_muddati_otgan_dori_sotilmaydi(db):
    with pytest.raises(ValueError):
        sot(db, "ali", 2, 1)


def test_sql_inyeksiya(db):
    assert qidir(db, "' OR '1'='1") == []


def test_bosh_nomli_dori_qoshilmaydi(db):
    with pytest.raises(ValueError):
        dori_qosh(db, "   ", 1000, 1, "2027-01-01")
