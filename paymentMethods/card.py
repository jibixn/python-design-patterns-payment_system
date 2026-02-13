
from paymentMethods.base import base

class card(base):
        def __init__(self, payment_behaviour, verification_behaviour):
            super().__init__(
                payment_behaviour,
                verification_behaviour
            )     
        def refund(self):
            print("Card refund logic")
    
        