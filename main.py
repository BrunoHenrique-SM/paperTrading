from secrets import api_key, api_secret
from binance.client import Client 
from binance import BinanceSocketManager 

client = Client(api_key,api_secret)

#pegar informações da nossa conta
info = client.get_account()
for item in info:
    print(item)

#saldos dos ativos
for i in info["balances"]:
    if float(i["free"]) > 0:
        print(i)
#print(info["balances"])