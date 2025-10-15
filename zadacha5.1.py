def find_outlier(integers):
    s1 = [i for i in integers if i % 2 != 0] #список нечотних
    s2 = [i for  i in integers if i % 2 == 0]#список чотних
    return s2[0] if len(s1)>len(s2) else s1[0] #входящий список проверяем
    #если список s1>s2 то искомий ,единственный ,елемент будет в коротшем списке
    # под индексом 0
