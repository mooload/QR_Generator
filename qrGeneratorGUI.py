from tkinter import *
from tkinter.messagebox import showinfo, showerror
import pyqrcode
import os

def generate_qr():
    data = data_entry.get()
    name = name_entry.get()
    
    if not data:
        showerror("Error", "Please enter data for QR code!")
        return
    
    try:
        # Generate QR code
        qr = pyqrcode.create(data)
        
        # Use custom name or default
        filename = f"{name}.png" if name else "qr_code"
        qr.png(filename, scale=10)
        
        showinfo("Success", f"QR Code generated as '{filename}'")
        status_label.config(text=f"✅ Generated: {filename}")
        
    except Exception as e:
        showerror("Error", f"Failed to generate QR code: {str(e)}")

# Create window
root = Tk()
root.title("QR Code Generator")
root.geometry("400x300")
root.configure(bg="#f0f0f0")

# Title
title = Label(root, text="QR Code Generator", font=("Arial", 20, "bold"), bg="#f0f0f0")
title.pack(pady=20)

# Data input
Label(root, text="Enter Data (URL/Text):", font=("Arial", 12), bg="#f0f0f0").pack()
data_entry = Entry(root, width=40, font=("Arial", 11))
data_entry.pack(pady=10)

# Name input
Label(root, text="QR Code Name (optional):", font=("Arial", 12), bg="#f0f0f0").pack()
name_entry = Entry(root, width=40, font=("Arial", 11))
name_entry.pack(pady=10)

# Generate button
generate_btn = Button(root, text="Generate QR Code", command=generate_qr, 
                     font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", 
                     padx=20, pady=10)
generate_btn.pack(pady=20)

# Status label
status_label = Label(root, text="Ready to generate QR code", font=("Arial", 10), bg="#f0f0f0")
status_label.pack(pady=10)

root.mainloop()