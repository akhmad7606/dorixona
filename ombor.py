"""Dorilar ombori: qo'shish va qidirish."""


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
