"""Dorilar ombori: qo'shish va qidirish."""
from datetime import date, timedelta



def dori_qosh(db, nom, narx, qoldiq, muddat):
    if not nom.strip():
        raise ValueError("Dori nomi bo'sh bo'lmasligi kerak")
    cur = db.execute(
        "INSERT INTO dori(nom, narx, qoldiq, muddat) VALUES(?,?,?,?)",
        (nom, narx, qoldiq, muddat))
    db.commit()
    return cur.lastrowid


def qidir(db, matn):
    sql = "SELECT nom, narx, qoldiq FROM dori WHERE nom LIKE ?"
    return db.execute(sql, (f"%{matn}%",)).fetchall()


def muddati_yaqin(db, kun=30, bugun=None):
    bugun = bugun or date.today()
    chegara = bugun + timedelta(days=kun)
    sql = ("SELECT nom, muddat FROM dori WHERE muddat BETWEEN ? AND ? "
           "ORDER BY muddat")
    return db.execute(sql, (bugun.isoformat(), chegara.isoformat())).fetchall()
