

class base():    
    def __init__(self, payment, verification : list):
        self.paymentBehavior = payment
        self.verificationBehaviour = verification
    
    def performPayment(self):        
        self.paymentBehavior.startPayment()
    
    def performVerification(self):
       for v in self.verificationBehaviour:
           v.startVerification()
    
    def printReceipt(self):
        print("Print Receipt")