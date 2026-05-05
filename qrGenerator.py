import qrcode

# Create QR code object
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Add data to QR code
qr.add_data("https://drive.google.com/file/d/1CXNlrYUuQf4IXpzTq3Pk2apJflaes1rv/view?usp=sharing")
qr.make(fit=True)

# Create image
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code
img.save("my_qrcode.png")
print("✅ QR Code generated successfully as 'my_qrcode.png'")