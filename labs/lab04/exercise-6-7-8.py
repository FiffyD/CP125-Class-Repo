#Exercise 6
def find_overdraft_days(balance, transactions):
    overdraft_days = []
    i = 0
    while i < len(transactions):
        balance += transactions[i]
        if balance < 0:
            overdraft_days.append(i)
        i = i + 1
    return overdraft_days

#Exercise 7
def get_dry_spells(rainfall):
    spells = []
    count = 0
    for rain in rainfall:
        if rain == 0:
            count = count + 1
        else :
            if count > 0:
                spells.append(count)
                count = 0
    if count > 0:
        spells.append(count)
    return spells

def find_longest_dry_spell(rainfall):
    spells = get_dry_spells(rainfall)
    if len(spells)== 0:
        return 0
    return max(spells)

#Exercise 8 
def find_personal_beats(times):
    bests = []
    best = float('inf')
    for i in range(len(times)):
       if times[i] < best:
          bests.append(i)
          best = times[i]
    return bests
