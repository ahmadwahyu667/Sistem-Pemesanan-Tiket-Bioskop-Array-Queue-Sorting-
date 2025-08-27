import tkinter as tk
from tkinter import messagebox, ttk

# Array untuk menyimpan data pemesan tiket
data_pemesan = []

# List digunakan sebagai antrian (queue)
antrian = []


# Fungsi untuk menambahkan orang ke dalam antrian
def tambah_antrian():
    nama = entry_nama.get().strip()
    kursi = entry_kursi.get().strip()

    if not nama or not kursi:
        messagebox.showwarning("Peringatan", "Nama dan Nomor Kursi harus diisi!")
        return

    try:
        kursi = int(kursi)
    except ValueError:
        messagebox.showerror("Error", "Nomor kursi harus berupa angka!")
        return

    antrian.append({"nama": nama, "kursi": kursi})
    messagebox.showinfo("Info", f"Pemesan {nama} masuk ke antrian.")
    entry_nama.delete(0, tk.END)
    entry_kursi.delete(0, tk.END)
    update_tabel()


# Fungsi untuk memproses antrian
def proses_antrian():
    if antrian:
        pemesan = antrian.pop(0)
        data_pemesan.append(pemesan)
        messagebox.showinfo(
            "Sukses", f"✅ Pemesan {pemesan['nama']} berhasil memesan kursi {pemesan['kursi']}."
        )
        update_tabel()
    else:
        messagebox.showwarning("Peringatan", "Antrian kosong!")


# Fungsi untuk menampilkan semua data pemesan
def update_tabel(sorted_data=None):
    for item in tabel.get_children():
        tabel.delete(item)

    if sorted_data is None:
        for i, p in enumerate(data_pemesan, 1):
            tabel.insert("", "end", values=(i, p["nama"], p["kursi"]))
    else:
        for i, p in enumerate(sorted_data, 1):
            tabel.insert("", "end", values=(i, p["nama"], p["kursi"]))


# Fungsi untuk urutkan nama
def urutkan_nama():
    if not data_pemesan:
        messagebox.showinfo("Info", "Belum ada pemesan.")
        return
    sorted_data = data_pemesan[:]
    n = len(sorted_data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if sorted_data[j]["nama"] > sorted_data[j + 1]["nama"]:
                sorted_data[j], sorted_data[j + 1] = sorted_data[j + 1], sorted_data[j]
    update_tabel(sorted_data)


# Fungsi untuk urutkan kursi
def urutkan_kursi():
    if not data_pemesan:
        messagebox.showinfo("Info", "Belum ada pemesan.")
        return
    sorted_data = data_pemesan[:]
    n = len(sorted_data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if sorted_data[j]["kursi"] > sorted_data[j + 1]["kursi"]:
                sorted_data[j], sorted_data[j + 1] = sorted_data[j + 1], sorted_data[j]
    update_tabel(sorted_data)


# ================= GUI ==================
root = tk.Tk()
root.title("Sistem Pemesanan Tiket Bioskop")
root.geometry("500x400")

# Frame input
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Nama:").grid(row=0, column=0, padx=5, pady=5)
entry_nama = tk.Entry(frame_input)
entry_nama.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="No Kursi:").grid(row=1, column=0, padx=5, pady=5)
entry_kursi = tk.Entry(frame_input)
entry_kursi.grid(row=1, column=1, padx=5, pady=5)

btn_tambah = tk.Button(frame_input, text="Tambah Antrian", command=tambah_antrian, bg="#4CAF50", fg="white")
btn_tambah.grid(row=0, column=2, padx=10)

btn_proses = tk.Button(frame_input, text="Proses Antrian", command=proses_antrian, bg="#2196F3", fg="white")
btn_proses.grid(row=1, column=2, padx=10)

# Tabel Data Pemesan
kolom = ("No", "Nama", "Kursi")
tabel = ttk.Treeview(root, columns=kolom, show="headings", height=8)
for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, anchor="center")
tabel.pack(pady=10, fill="x", padx=10)

# Tombol urutkan
frame_sort = tk.Frame(root)
frame_sort.pack(pady=10)

btn_sort_nama = tk.Button(frame_sort, text="Urutkan Nama (A-Z)", command=urutkan_nama, bg="#FF9800", fg="white")
btn_sort_nama.grid(row=0, column=0, padx=10)

btn_sort_kursi = tk.Button(frame_sort, text="Urutkan Kursi (Kecil-Besar)", command=urutkan_kursi, bg="#9C27B0", fg="white")
btn_sort_kursi.grid(row=0, column=1, padx=10)

root.mainloop()
