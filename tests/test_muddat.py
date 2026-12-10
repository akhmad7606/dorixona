from datetime import date

from db import ulan
from ombor import dori_qosh, muddati_yaqin


def test_faqat_30_kun_ichidagilar():
    db = ulan()
    for nom, muddat in [("A", "2026-12-20"), ("B", "2027-06-01"), ("C", "2026-01-01")]:
        dori_qosh(db, nom, 1000, 1, muddat)
    assert muddati_yaqin(db, bugun=date(2026, 12, 10)) == [("A", "2026-12-20")]
