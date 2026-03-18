class Money:
    def __init__(self,pulBirligi):
        self.pulBirligi = pulBirligi
class MoneyBox:
    pullarQiymati = []
    def __init__(self,pulSigimi):
        self.pulSigimi = pulSigimi
    def solish(self,money):
        self.pullarQiymati.append(money)
    def pullarSoni(self):
        print(" qutidagi pullar soni: ", len(self.pullarQiymati))              
    def    getMoneyCount(self):
        summa = 0
        for money in self.pullarQiymati:
            summa += money.pulBirligi
        print(summa)
        
quti1 = Money(1000)
quti2 = Money(5000)
box = MoneyBox(5)
box.solish(quti1)
box.solish(quti1)
box.solish(quti2)
box.pullarSoni()
box.getMoneyCount()


  
      
        
    

    
    

        
        
       