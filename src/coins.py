from errors import InvalidCoin
class Coins:
    def __init__(self):
        self._coins={1:10,2:10,5:10,10:10,20:10,50:10,100:10,200:10,500:10}

    def add_coin(self,coin):
        if coin not in self._coins:
            raise InvalidCoin("Nie jest to moneta")
        self._coins[coin]+=1

    def give_change(self):
        pass