season = input("Какое время года? ")
weather = input("Какая сейчас погода? ")

if season == "зима":
    if weather == "солнечно":
        print("Наденьте куртку")
    elif weather == "снег":
        print("Наденьте пуховик")
    elif weather == "метель":
        print("Не выходите из дома. Лучше подготовьтесь к контрольной по питону")
    elif weather == "дождь":
        print("Не бывает у нас такого")
    else:
        print("В моей базе нет такого :(")

if season == "лето":
    if weather == "солнечно":
        print("Наденьте майку")
    elif weather == "снег":
        print("Не бывает такого")
    elif weather == "шторм":
        print("😭")
    elif weather == "дождь":
        print("Наденьте дождевик и резиновые сапоги")
    else:
        print("В моей базе нет такого :(")
if season == "осень":
    if weather == "солнечно":
        print("Наденьте кофту")
    elif weather == "снег":
        print("Наденьте куртку")
    elif weather == "шторм":
        print("Не ходите на улицу")
    elif weather == "дождь":
        print("Наденьте дождевик и резиновые сапоги")
    else:
        print("В моей базе нет такого :(")
if season == "весна":
    if weather == "солнечно":
        print("Наденьте ветровку")
    elif weather == "снег":
        print(":(")
    elif weather == "Луж много":
        print("Возьмите лодку")
    elif weather == "дождь":
        print("Наденьте дождевик и резиновые сапоги")
    else:
        print("В моей базе нет такого :(")