import requests

r = requests.get("https://wttr.in/Cairo?format=j1")

Temp = r.json()['current_condition'][0]['temp_C']
Desc = r.json()['current_condition'][0]['weatherDesc'][0]['value']

print(
f'The Temperature is: {Temp}\n\
The Weather is: {Desc}')