from src.modules.raw_json_get import raw_to_clear_json_get
from src.modules.sorted_file import sorted_for_user
from src.modules.del_some_id import del_id


def main():
    try:
        print("Приветствую пользователь!\n Начало программы по поиску вакансий на сайте HH.ru\n")

        print(raw_to_clear_json_get())
        # Нужна ли сортировка
        if_sorted_need = input('Нужна ли дополнительная сортировка вакансий? [да/нет]\n')
        if if_sorted_need.lower() == "да":

            print(sorted_for_user())
            # Узнаём у пользователя нужно ли удалить
            print(del_id())
        # Узнаём у пользователя нужно ли удалить
        else:
            print(del_id())
    finally:
        print('Программа завершила работу, благодарю что воспользовались моей программой !')


if __name__ == "__main__":
    main()
