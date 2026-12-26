import random 
count = 0   
for number in range(10):
    player = int(input("Сделайте ход 1-камень 2-ножницы 3-бумага:"))
    if player == 1:
        print("Ваш ход - камень")
    elif player == 2:
        print("Ваш ход - ножницы")
    elif player == 3:
        print("Ваш ход - бумага")
    comp = random.randint(1, 3)
    if comp == 1:
        print("Ход компьютера - камень")
    elif comp == 2:
        print("Ход компьютера - ножницы")
    elif comp == 3:
        print("Ход компьютера - бумага")

    if player == comp:
        print("Ничья")
    elif player == 2 and comp == 1:
        print("компьютер победил")
    elif player == 3 and comp == 1:
        print("Победил игрок")
        count += 1
    elif player == 1 and comp == 2:
        print("Победил игрок")
        count += 1
    elif player == 1 and comp == 3:
        print("Победил компьютер")
    elif player == 2 and comp == 3:
        print("победил игрок")
        count += 1
    elif player == 3 and comp == 2:
        print("победил компьютер")

    print(f"Ты победил {count} раз")
    if count == 3:
        break
    





