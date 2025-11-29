#!/usr/bin/env python3
"""
gui_app.py
Python Tkinter GUI for your EV Aggregator project.
Place this file in the same folder as users.txt, admin.txt, stations.txt, bookings.txt, bills.txt
Run: python gui_app.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import os
import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))

USERS_FILE = os.path.join(ROOT, "users.txt")
ADMIN_FILE = os.path.join(ROOT, "admin.txt")
STATIONS_FILE = os.path.join(ROOT, "stations.txt")
BOOKINGS_FILE = os.path.join(ROOT, "bookings.txt")
BILLS_FILE = os.path.join(ROOT, "billing.txt")

GST_RATE = 0.18


# ---------- Utilities ----------
def ensure_files_exist():
    for f in (USERS_FILE, ADMIN_FILE, STATIONS_FILE, BOOKINGS_FILE, BILLS_FILE):
        if not os.path.exists(f):
            with open(f, "w", encoding="utf-8") as _:
                pass

def generate_user_id():
    # Default start UID1001
    if not os.path.exists(USERS_FILE):
        return "UID1001"
    last_id = "UID1000"
    with open(USERS_FILE, "r", encoding="utf-8") as fin:
        for line in fin:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) >= 1:
                last_id = parts[0]
    try:
        num = int(last_id[3:])
        return "UID" + str(num + 1)
    except:
        return "UID1001"

def read_admins():
    admins = []
    if os.path.exists(ADMIN_FILE):
        with open(ADMIN_FILE,"r",encoding="utf-8") as f:
            for line in f:
                line=line.strip()
                if not line: continue
                parts=line.split()
                if len(parts)>=2:
                    admins.append((parts[0],parts[1]))
    return admins

def read_users():
    users = []
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE,"r",encoding="utf-8") as f:
            for line in f:
                line=line.strip()
                if not line: continue
                parts=line.split()
                if len(parts) >= 3:
                    users.append((parts[0], parts[1], parts[2]))  # id, username, pass
                elif len(parts) == 2:
                    users.append(("", parts[0], parts[1]))
    return users

def read_stations():
    stations = []
    if os.path.exists(STATIONS_FILE):
        with open(STATIONS_FILE,"r",encoding="utf-8") as f:
            for line in f:
                line=line.strip()
                if not line: continue
                parts = line.split()
                # Expect: ID Name Location Slots Price (but accept flexible)
                stations.append(parts)
    return stations

def append_line(path, line):
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def overwrite_file(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for l in lines:
            f.write(l + "\n")

# ---------- Business logic (GUI uses these) ----------
def register_user(username, password):
    if not username or not password:
        return False, "Please provide username and password."
    users = read_users()
    for (_, u, _) in users:
        if u == username:
            return False, "Username already exists."
    uid = generate_user_id()
    append_line(USERS_FILE, f"{uid} {username} {password}")
    return True, uid

def check_login(username, password):
    # check admin
    admins = read_admins()
    for auser, apass in admins:
        if auser == username and apass == password:
            return "admin", None
    # check users
    users = read_users()
    for uid, u, p in users:
        if u == username and p == password:
            return "user", uid
    return "invalid", None

def add_station(id_, name, location, slots, price):
    if not all((id_, name, location, slots, price)):
        return False, "Fill all fields."
    # store as: ID Name Location Slots Price
    append_line(STATIONS_FILE, f"{id_} {name} {location} {slots} {price}")
    return True, "Station added."

def delete_station_by_id(id_):
    rows = read_stations()
    new = []
    found = False
    for parts in rows:
        if parts and parts[0] == id_:
            found = True
            continue
        new.append(" ".join(parts))
    if not found:
        return False, "Station ID not found."
    overwrite_file(STATIONS_FILE, new)
    return True, "Deleted."

def search_stations(keyword):
    keyword = keyword.lower().strip()
    if not keyword:
        return read_stations()
    res = []
    for parts in read_stations():
        line = " ".join(parts).lower()
        if keyword in line:
            res.append(parts)
    return res

def book_slot(user, station_name, slot):
    if not user or not station_name or not slot:
        return False, "Fill all fields."
    t = datetime.datetime.now().isoformat(sep=' ', timespec='seconds')
    line = f"User: {user} | Station: {station_name} | Slot: {slot} | Time: {t}"
    append_line(BOOKINGS_FILE, line)
    return True, "Booking confirmed."

def read_bookings_for_user(user):
    res=[]
    if not os.path.exists(BOOKINGS_FILE):
        return res
    with open(BOOKINGS_FILE,"r",encoding="utf-8") as f:
        for line in f:
            if user in line:
                res.append(line.strip())
    return res

def generate_bill(user, station, rate, units):
    try:
        rate = float(rate); units = float(units)
    except:
        return False, "Enter valid numeric rate and units."
    amount = rate * units
    tax = amount * GST_RATE
    total = amount + tax
    line = f"User: {user} | Station: {station} | Units: {units} | Amount: {amount:.2f} | Tax: {tax:.2f} | Total: {total:.2f}"
    append_line(BILLS_FILE, line)
    return True, line

def read_bills_for_user(user):
    res=[]
    if not os.path.exists(BILLS_FILE):
        return res
    with open(BILLS_FILE,"r",encoding="utf-8") as f:
        for line in f:
            if user in line:
                res.append(line.strip())
    return res

# ---------- GUI ----------
class App:
    def __init__(self, root):
        self.root = root
        root.title("EV Aggregator GUI")
        root.geometry("800x560")
        self.current_role = None
        self.current_user = None   # username string
        ensure_files_exist()
        self.build_login()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def build_login(self):
        self.clear()
        frm = ttk.Frame(self.root, padding=20)
        frm.pack(fill="both", expand=True)

        ttk.Label(frm, text="EV Aggregator", font=("Arial", 18)).pack(pady=6)
        ttk.Label(frm, text="Login", font=("Arial", 14)).pack(pady=6)

        user_var = tk.StringVar()
        pass_var = tk.StringVar()

        ttk.Label(frm, text="Username:").pack(anchor="w")
        ttk.Entry(frm, textvariable=user_var).pack(fill="x")
        ttk.Label(frm, text="Password:").pack(anchor="w")
        ttk.Entry(frm, textvariable=pass_var, show="*").pack(fill="x")

        def on_login():
            u = user_var.get().strip()
            p = pass_var.get().strip()
            role, uid = check_login(u, p)
            if role == "invalid":
                messagebox.showerror("Login", "Invalid credentials")
                return
            self.current_role = role
            self.current_user = u
            if role == "admin":
                self.build_admin_dashboard()
            else:
                self.build_user_dashboard(uid)
        def on_register():
            self.build_register()

        ttk.Button(frm, text="Login", command=on_login).pack(pady=8)
        ttk.Button(frm, text="Register", command=on_register).pack()
        ttk.Label(frm, text="(Admin accounts are in admin.txt)").pack(pady=8)

    def build_register(self):
        self.clear()
        frm=ttk.Frame(self.root,padding=16)
        frm.pack(fill="both",expand=True)
        ttk.Label(frm, text="Register New User", font=("Arial",16)).pack(pady=6)
        user_var = tk.StringVar()
        pass_var = tk.StringVar()
        ttk.Label(frm, text="Username:").pack(anchor="w")
        ttk.Entry(frm, textvariable=user_var).pack(fill="x")
        ttk.Label(frm, text="Password:").pack(anchor="w")
        ttk.Entry(frm, textvariable=pass_var, show="*").pack(fill="x")

        def do_register():
            u = user_var.get().strip(); p = pass_var.get().strip()
            ok, info = register_user(u,p)
            if ok:
                messagebox.showinfo("Register", f"Registered! Your UID: {info}")
                self.build_login()
            else:
                messagebox.showerror("Register", info)

        ttk.Button(frm, text="Create Account", command=do_register).pack(pady=8)
        ttk.Button(frm, text="Back", command=self.build_login).pack()

    # ---------------- Admin ----------------
    def build_admin_dashboard(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=f"Admin Dashboard ({self.current_user})", font=("Arial",16)).pack()
        btn_fr = ttk.Frame(frame)
        btn_fr.pack(pady=8)
        ttk.Button(btn_fr, text="Station Management", command=self.build_station_management).pack(side="left", padx=6)
        ttk.Button(btn_fr, text="Search Stations", command=self.build_search_ui).pack(side="left", padx=6)
        ttk.Button(btn_fr, text="Logout", command=self.logout).pack(side="left", padx=6)

    def build_station_management(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Station Management", font=("Arial",14)).pack()

        # Add station inputs
        id_var = tk.StringVar(); name_var = tk.StringVar(); loc_var=tk.StringVar()
        slots_var = tk.StringVar(); price_var = tk.StringVar()

        form = ttk.Frame(frame); form.pack(pady=10, fill="x")
        ttk.Label(form, text="ID:").grid(row=0,column=0,sticky="w"); ttk.Entry(form, textvariable=id_var).grid(row=0,column=1,sticky="ew")
        ttk.Label(form, text="Name:").grid(row=1,column=0,sticky="w"); ttk.Entry(form, textvariable=name_var).grid(row=1,column=1,sticky="ew")
        ttk.Label(form, text="Location:").grid(row=2,column=0,sticky="w"); ttk.Entry(form, textvariable=loc_var).grid(row=2,column=1,sticky="ew")
        ttk.Label(form, text="Slots:").grid(row=3,column=0,sticky="w"); ttk.Entry(form, textvariable=slots_var).grid(row=3,column=1,sticky="ew")
        ttk.Label(form, text="Price:").grid(row=4,column=0,sticky="w"); ttk.Entry(form, textvariable=price_var).grid(row=4,column=1,sticky="ew")
        form.columnconfigure(1, weight=1)

        def do_add():
            ok, info = add_station(id_var.get().strip(), name_var.get().strip(), loc_var.get().strip(), slots_var.get().strip(), price_var.get().strip())
            if ok:
                messagebox.showinfo("Station", info)
                id_var.set(""); name_var.set(""); loc_var.set(""); slots_var.set(""); price_var.set("")
                refresh_list()
            else:
                messagebox.showerror("Station", info)

        def refresh_list():
            for w in listbox.get_children():
                listbox.delete(w)
            for parts in read_stations():
                listbox.insert("", "end", values=parts)

        ttk.Button(frame, text="Add Station", command=do_add).pack()
        cols = ("ID","Name","Location","Slots","Price")
        listbox = ttk.Treeview(frame, columns=cols, show="headings", height=8)
        for c in cols: listbox.heading(c, text=c)
        listbox.pack(fill="both",expand=True,pady=8)
        refresh_list()

        def del_selected():
            sel = listbox.selection()
            if not sel:
                messagebox.showinfo("Delete", "Select a station row.")
                return
            vals = listbox.item(sel[0], "values")
            sid = vals[0]
            ok, info = delete_station_by_id(sid)
            if ok:
                messagebox.showinfo("Delete", info)
                refresh_list()
            else:
                messagebox.showerror("Delete", info)

        ttk.Button(frame, text="Delete Selected", command=del_selected).pack(pady=4)
        ttk.Button(frame, text="Back", command=self.build_admin_dashboard).pack(pady=4)

    # ---------------- User ----------------
    def build_user_dashboard(self, uid=None):
        self.clear()
        frame = ttk.Frame(self.root,padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=f"User Dashboard ({self.current_user})", font=("Arial",16)).pack()
        ttk.Button(frame, text="Search Station", command=self.build_search_ui).pack(pady=6)
        ttk.Button(frame, text="Book Slot", command=self.build_booking_ui).pack(pady=6)
        ttk.Button(frame, text="View My Bookings", command=self.build_view_bookings).pack(pady=6)
        ttk.Button(frame, text="Generate Bill", command=self.build_billing_ui).pack(pady=6)
        ttk.Button(frame, text="View My Bills", command=self.build_view_bills).pack(pady=6)
        ttk.Button(frame, text="Logout", command=self.logout).pack(pady=6)

    def build_search_ui(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Search Stations", font=("Arial",14)).pack()
        qvar = tk.StringVar()
        ttk.Entry(frame, textvariable=qvar).pack(fill="x", pady=6)
        tree = ttk.Treeview(frame, columns=("ID","Name","Location","Slots","Price"), show="headings")
        for c in ("ID","Name","Location","Slots","Price"): tree.heading(c,text=c)
        tree.pack(fill="both", expand=True, pady=6)

        def do_search():
            q = qvar.get().strip()
            rows = search_stations(q)
            for w in tree.get_children(): tree.delete(w)
            for parts in rows:
                # pad/truncate so 5 cols
                vals = parts + ([""] * 5)
                tree.insert("", "end", values=vals[:5])

        ttk.Button(frame, text="Search", command=do_search).pack()
        ttk.Button(frame, text="Back", command=(self.build_admin_dashboard if self.current_role=="admin" else self.build_user_dashboard)).pack(pady=6)

    def build_booking_ui(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Book Slot", font=("Arial",14)).pack()
        user_label = ttk.Label(frame, text=f"User: {self.current_user}"); user_label.pack()
        station_var = tk.StringVar(); slot_var = tk.StringVar()
        ttk.Label(frame, text="Station (exact):").pack(anchor="w")
        ttk.Entry(frame, textvariable=station_var).pack(fill="x")
        ttk.Label(frame, text="Slot time (e.g. 6PM-7PM):").pack(anchor="w")
        ttk.Entry(frame, textvariable=slot_var).pack(fill="x")

        def do_book():
            ok, info = book_slot(self.current_user, station_var.get().strip(), slot_var.get().strip())
            if ok:
                messagebox.showinfo("Booking", info)
            else:
                messagebox.showerror("Booking", info)

        ttk.Button(frame, text="Book", command=do_book).pack(pady=6)
        ttk.Button(frame, text="Back", command=lambda: self.build_user_dashboard(None)).pack(pady=4)

    def build_view_bookings(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12); frame.pack(fill="both",expand=True)
        ttk.Label(frame, text="My Bookings", font=("Arial",14)).pack()
        txt = tk.Text(frame, height=15); txt.pack(fill="both", expand=True)
        rows = read_bookings_for_user(self.current_user)
        txt.insert("1.0", "\n".join(rows))
        ttk.Button(frame, text="Back", command=lambda: self.build_user_dashboard(None)).pack(pady=6)

    def build_billing_ui(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12); frame.pack(fill="both",expand=True)
        ttk.Label(frame, text="Generate Bill", font=("Arial",14)).pack()
        station_var = tk.StringVar(); rate_var = tk.StringVar(); units_var=tk.StringVar()
        ttk.Label(frame, text="Station:").pack(anchor="w"); ttk.Entry(frame, textvariable=station_var).pack(fill="x")
        ttk.Label(frame, text="Rate per kWh:").pack(anchor="w"); ttk.Entry(frame, textvariable=rate_var).pack(fill="x")
        ttk.Label(frame, text="Units consumed (kWh):").pack(anchor="w"); ttk.Entry(frame, textvariable=units_var).pack(fill="x")

        def do_bill():
            ok, info = generate_bill(self.current_user, station_var.get().strip(), rate_var.get().strip(), units_var.get().strip())
            if ok:
                messagebox.showinfo("Bill", info)
            else:
                messagebox.showerror("Bill", info)

        ttk.Button(frame, text="Generate Bill", command=do_bill).pack(pady=6)
        ttk.Button(frame, text="Back", command=lambda: self.build_user_dashboard(None)).pack(pady=4)

    def build_view_bills(self):
        self.clear()
        frame = ttk.Frame(self.root,padding=12); frame.pack(fill="both",expand=True)
        ttk.Label(frame, text="My Bills", font=("Arial",14)).pack()
        txt = tk.Text(frame, height=15); txt.pack(fill="both", expand=True)
        rows = read_bills_for_user(self.current_user)
        txt.insert("1.0", "\n".join(rows))
        ttk.Button(frame, text="Back", command=lambda: self.build_user_dashboard(None)).pack(pady=6)

    def logout(self):
        self.current_role=None; self.current_user=None
        self.build_login()

def main():
    ensure_files_exist()
    root = tk.Tk()
    style = ttk.Style(root)
    if "clam" in style.theme_names():
        style.theme_use("clam")
    app = App(root)
    root.mainloop()

if __name__ == "__main__":
    main()
