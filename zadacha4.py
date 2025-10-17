def alphabet_position(text):
    return " ".join(str(ord(i) - 96)  # символ а=97 ,ord превращает символы в число
                    # join собирает строку в кучу через пробел
                    for i in text.lower()  # текст переводим в нижний регистр
                    if 'a' <= i <= 'z')  # алфавит от а до z
