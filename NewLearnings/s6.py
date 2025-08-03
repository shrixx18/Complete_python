# how to mask a credit card number
# parameter passed as  integer

def mask_credit_card(card_number):
    newNum = str(card_number)
    lastdigits = newNum[-4:]
    n = len(newNum[:-4])
    newl = []
    for i in range(n):
        newl.append('*')
    return ''.join(newl) + ''.join(lastdigits)
