def shop_program():
    shop = {
        "Цукерки": 20,
        "Шоколад": 35,
        "Печиво": 25,
        "Мармелад": 30
    }

    file = open("data/shop.txt", "a", encoding="utf-8")

    total = 0
    cart = []

    print("Магазин солодощів")
    print("Товари:")

    for item in shop:
        print(item, "-", shop[item], "грн")

    while True:
        choice = input("Введіть товар або 'вихід': ")

        if choice == "вихід":
            break

        if choice in shop:
            cart.append(choice)
            total = total + shop[choice]
            print("Додано")
        else:
            print("Немає такого товару")

    if total >= 100:
        total = total - 10
        print("Знижка 10 грн")

    print("Сума:", total, "грн")

    money = int(input("Скільки грошей маєте? "))

    if money >= total:
        print("Покупка успішна")
        change = money - total
    else:
        print("Недостатньо грошей")
        change = 0

    file.write("Покупка:\n")
    for item in cart:
        file.write(item + "\n")

    file.write("Сума: " + str(total) + " грн\n")
    file.write("Решта: " + str(change) + " грн\n")
    file.write("-----\n")

    file.close()
    print("Дані збережено у data/shop.txt")


shop_program()
