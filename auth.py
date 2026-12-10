"""Ro'yxatdan o'tkazish va tizimga kirish."""
import time

import bcrypt

MAKS_XATO = 5
BLOK_SONIYA = 15 * 60


def royxatdan_otkaz(db, login, parol, rol="sotuvchi"):
    if len(parol) < 8:
        raise ValueError("Parol kamida 8 belgi bo'lishi kerak")
    xesh = bcrypt.hashpw(parol.encode(), bcrypt.gensalt())
    db.execute("INSERT INTO foydalanuvchi(login, parol, rol) VALUES(?,?,?)",
               (login, xesh, rol))
    db.commit()


def kirish(db, login, parol, hozir=None):
    hozir = time.time() if hozir is None else hozir
    qator = db.execute(
        "SELECT parol, xato, blok_vaqti FROM foydalanuvchi WHERE login=?",
        (login,)).fetchone()
    if qator is None:
        return False
    xesh, xato, blok_vaqti = qator
    if hozir < blok_vaqti:
        return False
    togri = bcrypt.checkpw(parol.encode(), xesh)
    xato = 0 if togri else xato + 1
    if xato >= MAKS_XATO:
        xato, blok_vaqti = 0, hozir + BLOK_SONIYA
    db.execute("UPDATE foydalanuvchi SET xato=?, blok_vaqti=? WHERE login=?",
               (xato, blok_vaqti, login))
    db.commit()
    return togri
