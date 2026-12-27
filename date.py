import datetime

maintenant = datetime.datetime.now()

date = maintenant.strftime("%d/%m/%Y")
heure = maintenant.strftime("%H:%M:%S")

print("Date:")
print(date)

print("Heure:")
print(heure)
