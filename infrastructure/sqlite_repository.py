import sqlite3
import os
from domain.user import Doctor
from domain.ports import DocRepositoryPort

class SQLiteRepository(DocRepositoryPort):
    def __init__(self, db_path: str):
        self.db_path = os.path.abspath(db_path)
        self.txt_path = os.path.join(os.path.dirname(self.db_path), "citas_log.txt")
        
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)

        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS cita (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    doc_name TEXT, 
                    doc_especialidad TEXT, 
                    fecha_registro TEXT
                )
            """)
            conn.commit()

    def save(self, doctor: Doctor):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO cita (doc_name, doc_especialidad, fecha_registro) VALUES (?, ?, ?)", 
                (doctor.doc_name, doctor.doc_especialidad, doctor.fecha_registro)
            )
            conn.commit()
            last_id = cursor.lastrowid

        with open(self.txt_path, "a", encoding="utf-8") as f:
            f.write(f"ID: {last_id} | Dr: {doctor.doc_name} | Esp: {doctor.doc_especialidad} | Fecha: {doctor.fecha_registro}\n")

    def update(self, doctor: Doctor):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE cita SET fecha_registro = ?, doc_especialidad = ? WHERE doc_name = ?", 
                (doctor.fecha_registro, doctor.doc_especialidad, doctor.doc_name)
            )
            conn.commit()

    def delete(self, doc_name: str):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM cita WHERE doc_name = ?", (doc_name,))
            conn.commit()