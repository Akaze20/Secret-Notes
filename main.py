import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk, Image
from cryptography.fernet import Fernet
import base64
import hashlib

def generate_key(password: str) -> bytes:
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

def save_and_encrypt():
    text = textbox.get("1.0", tk.END).strip()
    password = entry_2.get().strip()

    if not text or not password:
        messagebox.showwarning("Eksik Bilgi", "Lütfen hem metin hem de anahtar girin!")
        return

    key = generate_key(password)
    fernet = Fernet(key)
    encrypted_text = fernet.encrypt(text.encode())

    with open("secret.txt", "wb") as f:
        f.write(encrypted_text)

    messagebox.showinfo("Başarılı", "Metin şifrelendi ve secret.txt dosyasına kaydedildi.")

def decode_text():
    password = entry_2.get().strip()

    if not password:
        messagebox.showwarning("Eksik Bilgi", "Lütfen anahtar girin!")
        return

    try:
        with open("secret.txt", "rb") as f:
            encrypted_text = f.read()

        key = generate_key(password)
        fernet = Fernet(key)
        decrypted_text = fernet.decrypt(encrypted_text).decode()

        textbox.delete("1.0", tk.END)
        textbox.insert(tk.END, decrypted_text)
        messagebox.showinfo("Başarılı", "Metin çözüldü.")
    except Exception:
        messagebox.showerror("Hata", "Anahtar yanlış veya dosya okunamadı!")

# --- Arayüz ---
window = tk.Tk()
window.title("Secret Notes")
window.minsize(width=500, height=800)

image_path = r"C:\Users\ACER\PycharmProjects\PythonProject\SecretNotes\download.png"
img = Image.open(image_path)
img = img.resize((150, 150))
img = ImageTk.PhotoImage(img)

panel = tk.Label(window, image=img)
panel.pack(side="top", pady=30)

my_label = tk.Label(window, fg="black", font=("Arial", 12), text="Enter your title")
my_label.pack(pady=5)
entry_1 = tk.Entry(window, width=40, font=("Arial", 12))
entry_1.pack(pady=5)

textbox = tk.Text(window, height=10, width=50, font=("Arial", 12))
textbox.insert(tk.END, "You can write there...")
textbox.pack(pady=20)

my_label2 = tk.Label(window, fg="black", font=("Arial", 10), text="Enter master key")
my_label2.pack(pady=5)
entry_2 = tk.Entry(window, width=40, font=("Arial", 12), show="*")
entry_2.pack(pady=5)

my_button = tk.Button(window, height=2, width=15, text="Save & Encrypt", font=("Arial", 10), command=save_and_encrypt)
my_button.pack(pady=5)
my_button2 = tk.Button(window, height=2, width=10, text="Decode", font=("Arial", 10), command=decode_text)
my_button2.pack(pady=5)

window.mainloop()


