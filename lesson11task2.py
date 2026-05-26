import collections

pets = {}


def get_suffix(age):
    if str(age)[-1] == "1" and age != 11:
        return "год"
    elif str(age)[-1] in ["2", "3", "4"] and age not in [12, 13, 14]:
        return "года"
    else:
        return "лет"


def create():
    if pets:
        last = max(pets.keys()) + 1
    else:
        last = 1

    name = input("Введите имя животного: ")
    species = input("Введите вид животного: ")
    age = int(input("Введите возраст животного: "))

    age_form = get_suffix(age)

    owner = input("Введите имя владельца: ")

    pets[last] = {
        "Имя питомца": name,
        "Вид питомца": species,
        "Возраст питомца": f"{age} {age_form}",
        "Имя владельца": owner
    }


def read(name):
    for animal in pets.values():
        if animal["Имя питомца"] == name:
            print(
                f'Это {animal["Вид питомца"]} '
                f'по кличке "{animal["Имя питомца"]}". '
                f'Возраст питомца: {animal["Возраст питомца"]}. '
                f'Имя владельца: {animal["Имя владельца"]}.'
            )
            return

    print("Вашего питомца нет в списке.")


def delete(name):
    to_delete = None

    for number, animal in pets.items():
        if animal["Имя питомца"] == name:
            to_delete = number
            break

    if to_delete:
        pets.pop(to_delete)
        print("Питомец удален")
    else:
        print("Питомец не найден")


def update(name):
    for number, animal in pets.items():

        if animal["Имя питомца"] == name:

            new_name = input("Введите новое имя животного: ")
            species = input("Введите новый вид животного: ")
            age = int(input("Введите новый возраст животного: "))

            age_form = get_suffix(age)

            owner = input("Введите имя владельца: ")

            pets[number] = {
                "Имя питомца": new_name,
                "Вид питомца": species,
                "Возраст питомца": f"{age} {age_form}",
                "Имя владельца": owner
            }

            print("Запись обновлена")
            return

    print("Питомец не найден")


def get_pet(id):
    return pets.get(id, False)


def pets_list():
    if not pets:
        print("Список питомцев пуст")
        return

    for number, pet in pets.items():
        print(f"ID: {number}")
        print(f'Имя питомца: {pet["Имя питомца"]}')
        print(f'Вид питомца: {pet["Вид питомца"]}')
        print(f'Возраст питомца: {pet["Возраст питомца"]}')
        print(f'Имя владельца: {pet["Имя владельца"]}')
        print()


command = ""

while command != "stop":
    print()
    print("Выберите операцию:")
    print("1. create")
    print("2. read")
    print("3. delete")
    print("4. update")
    print("5. get pet")
    print("6. pet list")
    print("Для выхода: stop")

    command = input().lower()

    if command == "1" or command == "create":
        create()
        print("Питомец успешно добавлен!")

    elif command == "2" or command == "read":
        name = input("Введите имя питомца: ")
        read(name)

    elif command == "3" or command == "delete":
        name = input("Введите имя питомца: ")
        delete(name)

    elif command == "4" or command == "update":
        name = input("Введите имя питомца: ")
        update(name)

    elif command == "5" or command == "get pet":
        id = int(input("Введите ID питомца: "))
        print(get_pet(id))

    elif command == "6" or command == "pet list":
        pets_list()

    elif command != "stop":
        print("Неверная операция")