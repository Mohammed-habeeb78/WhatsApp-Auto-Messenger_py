from tkinter import *
import main
from tkinter import messagebox


def work():
    number = number_entry.get().strip()
    msg = msg_entry.get("1.0", END).strip()
    hour = hour_entry.get().strip()
    minute = minute_entry.get().strip()

    if not number or not msg or not hour or not minute:
        messagebox.showwarning("Missing Info", "Please fill all fields.")
        return
    
    try:
        hour = int(hour)
        minute = int(minute)
        main.automatic_msg(number, msg, hour, minute)
        messagebox.showinfo("Success", f"Message scheduled for {hour}:{minute:02d}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send message:\n{e}")
    
# ---------- UI Setup ----------
root = Tk()
root.title("📱 WhatsApp Auto Messenger")
root.geometry("400x450")
root.config(bg="#f8f9fa")

# ---------- Title ----------
Label(root, text="📱 WhatsApp Auto Messenger", font=("Helvetica", 16, "bold"), bg="#f8f9fa", fg="#075E54").pack(pady=15)

# ---------- Input Fields ----------
Label(root, text="Phone Number (with country code):", bg="#f8f9fa", font=("Arial", 11)).pack()
number_entry = Entry(root, width=30, font=("Arial", 11))
number_entry.pack(pady=5)

Label(root, text="Message:", bg="#f8f9fa", font=("Arial", 11)).pack()
msg_entry = Text(root, width=35, height=6, font=("Arial", 10))
msg_entry.pack(pady=5)

Label(root, text="Hour (24-hour format):", bg="#f8f9fa", font=("Arial", 11)).pack()
hour_entry = Entry(root, width=10, font=("Arial", 11))
hour_entry.pack(pady=5)

Label(root, text="Minute:", bg="#f8f9fa", font=("Arial", 11)).pack()
minute_entry = Entry(root, width=10, font=("Arial", 11))
minute_entry.pack(pady=5)

# ---------- Button ----------
Button(
    root,
    text="Send Message",
    bg="#25D366",
    fg="white",
    font=("Arial", 13, "bold"),
    relief="flat",
    padx=10,
    pady=6,
    command = work
).pack(pady=20)

# ---------- Footer ----------
Label(
    root,
    text="Made with ❤️ in Python",
    font=("Arial", 9),
    bg="#f8f9fa",
    fg="gray"
).pack(side="bottom", pady=10)

root.mainloop()
