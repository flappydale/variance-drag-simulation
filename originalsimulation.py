import random 

def runsystem(pR, pReward, pWinrate):
    money = 1000
    for i in range(0,10000):
        risk = money * pR
        reward = money * (pReward*pR)
        if random.random() < pWinrate:
            money += reward
        else:
            money -= risk

    return money

a = 0
b = 0
for i in range(0, 1000):
    systemAtotal = runsystem(0.01, 2, 0.5)
    systemBtotal = runsystem(0.01, 5, 0.25)
    if systemAtotal > systemBtotal:
        a += 1
    else:
        b += 1

print (a)
print(b)

