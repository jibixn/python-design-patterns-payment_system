from paymentMethods.upi import upi
from paymentMethods.card import card
from behaviours.paymentBehaviours import scan_qr, enter_card_details
from behaviours.verificationBehaviours import otpVerification,biometricVerification
def main():    
    upiPayment = upi(
        payment_behaviour = scan_qr(),
        verification_behaviour = [otpVerification()]
    )   
    upiPayment.performVerification()
    upiPayment.performPayment()
    upiPayment.printReceipt()
    
    cardPayment = card(
        payment_behaviour = enter_card_details(),
        verification_behaviour = [otpVerification(), biometricVerification()]
    )   
    cardPayment.performVerification()
    cardPayment.performPayment()
    cardPayment.printReceipt()
    
if __name__ == "__main__":     
    main()