def number(bus_stops):
    people = 0
    for en, ex in bus_stops:
        people += en
        people -= ex
    return people

    # в автобус на остановках заходят(en) и выходят(ex) люди.
    # данние в виде массивов [en,ex].первий массив[en,0]
    # в автобусе всегда >=0 . ктото спит.