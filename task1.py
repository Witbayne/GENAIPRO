class Phoneuser:
    def __init__(self,name,network):
        self.name=name
        self.network=network
        self.airtime=0
        print(f"{self.name} joined the {self.network}")

        def buy_airtime(self,amount):
            self.airtime+=amount
            return f"self.name now has #{self.airtime}"
        
        #craeting a phone user
        dada=Phoneuser("wale dada","MTN")
        duro=Phoneuser("duro ade","airtel")
        print(dada.buy_airtime(200))
        print(duro.buy_airtime(100))
        print(self.airtime)
        print(dada.name)
        