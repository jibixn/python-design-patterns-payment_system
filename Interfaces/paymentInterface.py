from abc import ABC, abstractmethod
class Payments(ABC):
    @abstractmethod
    def startPayment(self):        
        pass
    
class Verifications(ABC):
    @abstractmethod
    def startVerification(self):
        pass