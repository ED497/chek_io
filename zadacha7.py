def rps(p1, p2):
    if (p1, p2) == ('scissors', 'paper'):
        return "Player 1 won!"
    elif (p1, p2) == ('rock', 'scissors'):
        return "Player 1 won!"
    elif (p1, p2) == ('paper', 'rock'):
        return "Player 1 won"
    elif (p1) == (p2):
        return "Draw"
    else:
        return "Player 2 won"
