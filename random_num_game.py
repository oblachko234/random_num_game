from random import randint
level = 1
money = 10
while money <= 1000000:
    print(f"Раунд: {level}, вы можете выиграть: {money} рублей")
    random_num = randint(1, 2)
    your_num = int(input("Введите число от 1 до 2: "))
    if your_num == random_num:
        print(f"Поздравляем, вы выиграли, ваш баланс: {money}")
        if money == 1000000:
            print("Поздравляем, вы стали миллионером!")
            break
        choice = input("Хотите продолжить или забрать деньги?(продолжить, забрать): ")
        if choice == "забрать":
            print(f"Поздравляем! Вы забираете {money} рублей")
            break
        else:
            print(f"Отлично, продолжаем! Денег: {money}, раунд: {level}")
            money *= 10
            level += 1
    else:
        print("Вы к сожалению проиграли, ваш баланс = 1")
        choice = input("Хотите начать заного?(продолжить, нет): ")
        if choice == "нет":
            print("Хорошо, завершаем игру")
            break
        else:
            print("Хорошо, продолжаем")
            level = 1
            money = 10