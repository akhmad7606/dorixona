"""Dorilar ombori: qo'shish va qidirish."""


def dori_qosh(db, nom, narx, qoldiq, muddat):
    cur = db.execute(
        "INSERT INTO dori(nom, narx, qoldiq, muddat) VALUES(?,?,?,?)",
        (nom, narx, qoldiq, muddat))
    db.commit()
    return cur.lastrowid


def qidir(db, matn):
    sql = f"SELECT nom, narx, qoldiq FROM dori WHERE nom LIKE '%{matn}%'"
    return db.execute(sql).fetchall()
