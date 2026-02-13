from Interfaces import paymentInterface

class otpVerification(paymentInterface.Verifications):    
    def startVerification(self):
        print("OTP Verification")
        
class biometricVerification(paymentInterface.Verifications):
    def startVerification(self):
        print("Biometric Verification")
        
class noVerification(paymentInterface.Verifications):
    def startVerification(self):
        print("No Verification") 