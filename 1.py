import qrcode

upi_id = input("Enter UPI ID: ")

phonepe_url = f"upi://pay?pa={upi_id}&pn=PhonePe&mc=1234&tid=1234567890&am=1.00&cu=INR&url=https://www.phonepe.com"
paytm_url = f"upi://pay?pa={upi_id}&pn=Paytm&mc=1234&tid=1234567890&am=1.00&cu=INR&url=https://www.paytm.com"
googlepay_url = f"upi://pay?pa={upi_id}&pn=GooglePay&mc=1234&tid=1234567890&am=1.00&cu=INR&url=https://pay.google.com"

phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
googlepay_qr = qrcode.make(googlepay_url)

phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")  
googlepay_qr.save("googlepay_qr.png")

#Display the qr codes
phonepe_qr.show()
paytm_qr.show()
googlepay_qr.show()