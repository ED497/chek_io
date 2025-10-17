def validate_hello(greetings):
    greetings = greetings.lower()
    return any( i in greetings for i in ['hello', 'ciao', 'salut', 'hallo','hola',
                                         'ahoj', 'czesc'])
# найти в данной строке приветствие на разних язиках
# любое из приветствий виведет True