def task1():
    s = "Python Programming"
    words = s.split()

    for word in words:
        print(word)


def task2():
    s = input("Введите строку: ")

    
    
    s = s.replace(" ", "").lower()

    if s == s[::-1]:
        print(True)
    else:
        print(False)


def task3():
    s = input("Введите строку: ")

    result = ""

    for ch in s:
        if ch not in result:
            result += ch

    print(result)


def task4():
    s = input("Введите строку: ")

    longest = ""

    for i in range(len(s)):
        current = ""

        for j in range(i, len(s)):
            if s[j] not in current:
                current += s[j]
            else:
                break

        if len(current) > len(longest):
            longest = current

    print("Самая длинная подстрока:", longest)


def task5():
    s = input("Введите строку: ")

    result = ""
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result += s[i - 1] + str(count)
            count = 1

    result += s[-1] + str(count)

    if len(result) < len(s):
        print(result)
    else:
        print(s)


print("Выберите задание:")
print("1 - Разделить строку на слова")
print("2 - Проверка на палиндром")
print("3 - Удалить повторяющиеся символы")
print("4 - Самая длинная подстрока без повторений")
print("5 - Сжатие строки")

choice = int(input("Введите номер задания: "))

match choice:
    case 1:
        task1()
    case 2:
        task2()
    case 3:
        task3()
    case 4:
        task4()
    case 5:
        task5()
    case _:
        print("Неверный номер")