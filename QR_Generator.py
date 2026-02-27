import qrcode
data = input("Enter text or link to convert into QR Code: ")
qr = qrcode.make(data)
qr.save("my_qr.png")
print("QR Code saved as my_qr.png")