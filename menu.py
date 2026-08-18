from backup import upload_picture, show_backup_info
from logger import show_logs
def menu(token, path):
    text = None
    while True:
        print()
        print("1. Ввести текст картинки")
        print("2. Загрузить картинку")
        print("3. Просмотреть информацию")
        print("4. Просмотреть логи")
        print("0. Выход")

        choice = input("Выберите действие: ")
        if choice == "1":
            new_text = input("Введите текст для картинки: ").strip()
            ### Проверка пустого ввода и защита от перезаписи переменной
            if not new_text:
                print("Текст не может быть пустым.")
                continue
            text = new_text
        elif choice == "2":
            if text is None:
                print("Вы не ввели текст для картинки!")
                continue
            try:
                upload_picture(text, token, path)
            except Exception as error:
                print(f"Ошибка: {error}")
        elif choice == "3":
            show_backup_info(token, path)
        elif choice == "4":
            show_logs()
        elif choice == "0":
            break
        else:
            print("Неизвестная команда. Выберите пункт от 0 до 4.")