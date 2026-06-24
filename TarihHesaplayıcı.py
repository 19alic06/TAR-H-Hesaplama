import tkinter as tk
from datetime import datetime

def hesapla():
    tarih_str = entry.get()
    try:
        
        tatil_tarihi = datetime.strptime(tarih_str, "%Y-%m-%d")
        bugun = datetime.now()
        kalan = tatil_tarihi - bugun
        etiket["text"] = f"Okul tatiline {kalan.days} gün kaldı."
    except ValueError:
        etiket["text"] = "Lütfen tarihi YYYY-MM-DD formatında girin!"


window = tk.Tk()
window.title("Tarih hesaplayicı")
window.geometry("500x200")
etiket = tk.Label(text=("Hasaplayacağınız Tarihi yazın"))
etiket.pack(side="top")
entry = tk.Entry(window)
entry.pack(pady=10)
entry.insert(0, "YYYY-MM-DD")  


buton = tk.Button(window, text="Tarihi Hesapla", fg="black", bg="white", command=hesapla)
buton.pack(pady=10)


etiket = tk.Label(window, text="Tarih= ")
etiket.pack(pady=10)

window.mainloop()
