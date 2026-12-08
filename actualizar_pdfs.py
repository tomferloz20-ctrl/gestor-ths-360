import sqlite3

conn = sqlite3.connect("ths_360.db")
cursor = conn.cursor()

mapeo_pdfs = [
    ("Políticas Públicas Nacionales", "Resolucion No 1444 de 2025.pdf"),
    ("Competencias", "Ley_1164_de_2007.pdf"),
    ("ReTHUS", "resolucion_minsaludps_1359_2023.pdf"),
    ("Contratación", "Ley 1438 de 2011.pdf"),
    ("Especializaciones", "Ley_1917_de_2018.pdf"),
    ("Observatorio THS", "Ley_1164_de_2007.pdf"),
    ("OCUPACOL", "Decreto_654_de_2021.pdf"),
    ("Educación", "Decreto_2376_de_2010.pdf"),
]

for eje, archivo in mapeo_pdfs:
    cursor.execute(
        "UPDATE politicas SET pdf_archivo = ? WHERE eje = ?",
        (archivo, eje),
    )

conn.commit()

for fila in cursor.execute("SELECT id, eje, pdf_archivo FROM politicas ORDER BY id"):
    print(fila)

conn.close()