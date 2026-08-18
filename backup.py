from yandex_disk import yandex_folder, yandex_geturl, yandex_upload, upload_json, yandex_download_json
from cataas import cat_picture
from logger import logger
from pprint import pprint
def upload_picture(text, token, path):
    logger.info("Начинаем загрузку картинки")
    try:
        data, file_name = cat_picture(text)
        file_size = len(data)
        logger.info(f"Картинка получена, размер {file_size}")
        yandex_folder(path, token)
        url_ya = yandex_geturl(file_name, token, path)
        yandex_upload(url_ya, data, file_name)
        upload_json(file_name, file_size, token,path)
    except Exception as error:
        logger.error(f"Ошибка при загрузке картинки: {error}")
        raise
def show_backup_info(token, path):
    backup_data = yandex_download_json(token, path)
    if backup_data is None:
        logger.info("Файл backup.json отсутствует")
        print("Информация отсутствует")
        return
    logger.info("Информация получена")
    pprint(backup_data)