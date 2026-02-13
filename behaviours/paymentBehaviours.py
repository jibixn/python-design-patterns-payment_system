from Interfaces import paymentInterface

class scan_qr(paymentInterface.Payments):    
    def startPayment(self):
        print("Scan QR")
        
class enter_upi_id(paymentInterface.Payments):
    def startPayment(self):
        print("Enter UPI ID")
        
class enter_card_details(paymentInterface.Payments):
    def startPayment(self):
        print("Enter Card Details") 