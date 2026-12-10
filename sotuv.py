"""Dori sotish."""
from datetime import date


def miqdor_tekshir(miqdor):
    if not isinstance(miqdor, int):
        return "Miqdor butun son bo'lishi kerak"
    if miqdor < 1 or miqdor > 100:
        return "Miqdor 1-100 oralig'ida bo'lishi kerak"
    return "OK"


def sot(db, login, dori_id, miqdor, bugun=None):
    xabar = miqdor_tekshir(miqdor)
    if xabar != "OK":
        raise ValueError(xabar)
    qator = db.execute("SELECT narx, qoldiq, muddat FROM dori WHERE id=?",
                       (dori_id,)).fetchone()
    if qator is None:
        raise ValueError("Dori topilmadi")
    narx, qoldiq, muddat = qator
    if date.fromisoformat(muddat) < (bugun or date.today()):
        raise ValueError("Dorining yaroqlilik muddati o'tgan")
    if miqdor > qoldiq:
        raise ValueError("Omborda yetarli emas")
    db.execute("UPDATE dori SET qoldiq=qoldiq-? WHERE id=?", (miqdor, dori_id))
    db.execute("INSERT INTO jurnal(login, amal) VALUES(?,?)",
               (login, f"sotuv: dori={dori_id}, miqdor={miqdor}"))
    db.commit()
    return narx * miqdor
