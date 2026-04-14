import qrcode

# ✅ Hosted website URL
url = "https://thecopperstillmenulist.netlify.app/"

# Create QR code instance
qr = qrcode.QRCode(
    version=2,  # slightly bigger for better scanning
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # high error correction
    box_size=10,  # size of each box
    border=4,     # border thickness
)

# Add the URL
qr.add_data(url)
qr.make(fit=True)

# Generate the image
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code image
img.save("bar_menu_live_qr.png")  # PNG for phone scanning
img.save("bar_menu_live_qr.pdf")  # PDF for printing

print("✅ QR code created successfully! Scan it to open your hosted landing page.")
