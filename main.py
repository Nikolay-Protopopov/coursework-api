from logger import logger
from getpass import getpass
from menu import menu
def main():
    logger.info("Программа запущена")
    token = getpass("Введите токен Яндекс.Диска: ")
    path = input("Введите название группы Нетологии: ").strip()
    if not token:
        print("Токен не введён")
        return
    if not path:
        print("Не введено название группы")
        return
    menu(token, path)
if __name__ == "__main__":
    main()

