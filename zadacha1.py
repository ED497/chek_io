def create_phone_number(n):
    num = ''.join(str(h) for h in n)
    return f'({num[0:3]}) {num[3:6]}-{num[6:]}'