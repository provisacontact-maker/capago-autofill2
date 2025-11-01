# app_src.py
# Full application implementation (Tkinter + SQLite)
import os
import sqlite3
from dataclasses import dataclass
from typing import List
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

DB_PATH = os.path.join(os.path.dirname(__file__), "clients.db")

@dataclass
class Client:
    title: str = "Mr"
    first_name: str = ""
    last_name: str = ""
    birth_date: str = ""
    mobile: str = ""
    email: str = ""
    email_confirm: str = ""
    passport: str = ""
    nationality: str = "Algérie"
    city: str = "Annaba"
    departure_date: str = ""
    trip_reason: str = "Tourisme"
    visa_type: str = "Schengen court séjour"
    applicant_category: str = "Visa de Primo-demandeur"

class ClientDB:
    def __init__(self, path: str):
        self.path = path
        self._ensure()

    def _ensure(self):
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                first_name TEXT,
                last_name TEXT,
                birth_date TEXT,
                mobile TEXT,
                email TEXT,
                email_confirm TEXT,
                passport TEXT,
                nationality TEXT,
                city TEXT,
                departure_date TEXT,
                trip_reason TEXT,
                visa_type TEXT,
                applicant_category TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        con.commit()
        con.close()

    def add(self, c: Client) -> int:
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute(
            """INSERT INTO clients (title, first_name, last_name, birth_date, mobile, email, email_confirm, passport, nationality, city, departure_date, trip_reason, visa_type, applicant_category)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                c.title, c.first_name, c.last_name, c.birth_date, c.mobile, c.email,
                c.email_confirm or c.email, c.passport, c.nationality, c.city,
                c.departure_date, c.trip_reason, c.visa_type, c.applicant_category,
            ),
        )
        con.commit()
        rowid = cur.lastrowid
        con.close()
        return rowid

    def all(self) -> List[dict]:
        con = sqlite3.connect(self.path)
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        cur.execute("SELECT * FROM clients ORDER BY id DESC")
        rows = [dict(r) for r in cur.fetchall()]
        con.close()
        return rows

    def search(self, q: str) -> List[dict]:
        like = f"%{q}%"
        con = sqlite3.connect(self.path)
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        cur.execute(
            """SELECT * FROM clients
            WHERE first_name LIKE ? OR last_name LIKE ? OR passport LIKE ? OR email LIKE ?
            ORDER BY id DESC""",
            (like, like, like, like),
        )
        rows = [dict(r) for r in cur.fetchall()]
        con.close()
        return rows

    def update(self, client_id: int, c: Client):
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute(
            """UPDATE clients SET
                title=?, first_name=?, last_name=?, birth_date=?, mobile=?, email=?, email_confirm=?, passport=?, nationality=?, city=?, departure_date=?, trip_reason=?, visa_type=?, applicant_category=?
            WHERE id=?""",
            (
                c.title, c.first_name, c.last_name, c.birth_date, c.mobile, c.email,
                c.email_confirm or c.email, c.passport, c.nationality, c.city,
                c.departure_date, c.trip_reason, c.visa_type, c.applicant_category, client_id,
            ),
        )
        con.commit()
        con.close()

    def delete(self, client_id: int):
        con = sqlite3.connect(self.path)
        cur = con.cursor()
        cur.execute("DELETE FROM clients WHERE id=?", (client_id,))
        con.commit()
        con.close()

def main():
    app = tk.Tk()
    app.title("Capago Autofill — PROVISA (Minimal)")
    app.geometry("800x520")
    db = ClientDB(DB_PATH)

    frm = ttk.Frame(app, padding=10)
    frm.pack(fill="both", expand=True)

    ttk.Label(frm, text="Prénom(s)").grid(row=0, column=0, sticky="w")
    first_var = tk.StringVar()
    ttk.Entry(frm, textvariable=first_var).grid(row=0, column=1, sticky="ew")

    ttk.Label(frm, text="Nom de famille").grid(row=1, column=0, sticky="w")
    last_var = tk.StringVar()
    ttk.Entry(frm, textvariable=last_var).grid(row=1, column=1, sticky="ew")

    ttk.Label(frm, text="Passeport").grid(row=2, column=0, sticky="w")
    passport_var = tk.StringVar()
    ttk.Entry(frm, textvariable=passport_var).grid(row=2, column=1, sticky="ew")

    ttk.Label(frm, text="Email").grid(row=3, column=0, sticky="w")
    email_var = tk.StringVar()
    ttk.Entry(frm, textvariable=email_var).grid(row=3, column=1, sticky="ew")

    btn_frame = ttk.Frame(frm)
    btn_frame.grid(row=4, column=0, columnspan=2, pady=8)

    def save():
        c = Client(first_name=first_var.get().strip(), last_name=last_var.get().strip(),
                   passport=passport_var.get().strip(), email=email_var.get().strip())
        if not c.first_name or not c.last_name or not c.passport:
            messagebox.showwarning("Champs manquants", "Nom, Prénom et Passeport sont obligatoires.")
            return
        db.add(c)
        messagebox.showinfo("OK", "Client enregistré.")

    def export_csv():
        rows = db.all()
        if not rows:
            messagebox.showinfo("Export", "Aucun client.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV","*.csv")], initialfile="clients.csv")
        if not path:
            return
        with open(path, "w", newline='', encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            for r in rows:
                w.writerow(r)
        messagebox.showinfo("Export", f"Exporté vers {path}")

    ttk.Button(btn_frame, text="Enregistrer", command=save).pack(side="left", padx=6)
    ttk.Button(btn_frame, text="Exporter CSV", command=export_csv).pack(side="left", padx=6)

    app.columnconfigure(1, weight=1)
    app.mainloop()
