import requests
import json
from logger import logger
YANDEX_API_URL = "https://cloud-api.yandex.net/v1/disk/resources"
def upload_json(file_name, file_size, token, path):
    ### смотрим есть ли файл
    logger.info(f"Обновление backup.json для файла: {file_name}")
    backup_data = yandex_download_json(token, path)
    if backup_data is None:
        ### если нет создаем структуру справочника
        logger.info("Файл backup.json отсутствует, создаём новый")
        backup_data = {
            "files": []
        }
    url_upload = yandex_geturl("backup.json", token, path)
    backup_data["files"].append({"file_name": file_name, "file_size": file_size})
    data = json.dumps(backup_data).encode("utf-8")
    try:
        result =  requests.put(url_upload, data=data, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка запроса при загрузке backup.json: {error}")
        raise Exception(f"Ошибка при загрузке backup.json: {error}")
    if result.status_code == 201:
        logger.info("Файл backup.json успешно загружен")
        return True
    logger.error(f"Ошибка загрузки backup.json: код {result.status_code}")
    raise Exception(f'error code {result.status_code}')

def yandex_folder(path_folder, token_ya):
    ###в этой создаем папку
    params = {
        "path": path_folder
    }

    headers = {
        "Authorization": f"OAuth {token_ya}"
    }
    logger.info(f"Проверяем наличие папки '{path_folder}'")
    try:
        response_ya = requests.put(YANDEX_API_URL, params=params, headers=headers, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка запроса при проверке наличия каталога: {error}")
        raise Exception(f"Ошибка запроса: {error}")
    ### 201 каталог создан, 409 каталог есть, но это не мешает продолжению выполнения программы
    if response_ya.status_code in (201, 409):
        if response_ya.status_code == 201:
            logger.info(f"Папка '{path_folder}' создана")
            return True
        elif response_ya.status_code == 409:
            logger.info(f"Папка '{path_folder}' уже существует")
            return True
    ### тут для отладки получаем и код и сообщение которое так же вернул яндекс если что-то не так
    logger.error(f"error code {response_ya.status_code}: {response_ya.text}")
    raise Exception(f"error code {response_ya.status_code}: {response_ya.text}")
def yandex_download_json(token_ya, path):
    '''
    эта функция скачивает json
    '''
    params = {
        "path": f"{path}/backup.json",
    }
    headers = {
        "Authorization": f"OAuth {token_ya}"
    }
    endpoint = "download"
    logger.info(f"Проверяем наличие backup.json в папке '{path}'")
    try:
        response_download_url = requests.get(YANDEX_API_URL + '/' + endpoint, params=params, headers=headers, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка запроса yandex: {error}")
        raise Exception(f"Ошибка запроса yandex: {error}")
    if response_download_url.status_code == 200:
        logger.info(f"backup.json найден, получаем ссылку для скачивания")
        data = response_download_url.json()
        url_download = data["href"]
        try:
            ### Пробуем скачать файл
            response_download = requests.get(url_download, timeout=10)
            if response_download.status_code == 200:
                logger.info(f"backup.json успешно скачан")
                return response_download.json()
            logger.error(
                f"Ошибка скачивания backup.json: "
                f"код {response_download.status_code}: {response_download.text}"
            )
            raise Exception(f'error code {response_download.status_code}')
        except requests.exceptions.RequestException as error:
            logger.error(f"Ошибка загрузки файла: {error}")
            raise Exception(f"Ошибка загрузки файла: {error}")
    if response_download_url.status_code == 404:
        logger.error(
            f"Ошибка получения ссылки на backup.json: "
            f"код {response_download_url.status_code}: {response_download_url.text}"
        )
        return None
    raise Exception(f'error code {response_download_url.status_code}')
def yandex_geturl(filename, token_ya, path_folder):
    ###в этой функции получаем ссылку для загрузки файла
    params = {
        "path": path_folder +"/" + filename,
        "overwrite": "true"
    }
    headers = {
        "Authorization": f"OAuth {token_ya}"
    }
    endpoint = 'upload'
    #получаем ответ от яндекса
    logger.info(f"Получаем URL для загрузки файла '{filename}'")
    try:
        response_ya = requests.get(YANDEX_API_URL + '/' + endpoint, params=params, headers=headers, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка запроса при получении URL для '{filename}': {error}")
        raise Exception(f"Ошибка запроса yandex: {error}")
    if response_ya.status_code == 200:
        logger.info(f"URL для загрузки файла '{filename}' успешно получен")
        data = response_ya.json()
        return data["href"]
    # print(response_ya.text)
    logger.error(
        f"Ошибка получения ссылки на {filename}: "
        f"код {response_ya.status_code}"
    )
    raise Exception(f'error code {response_ya.status_code}')

def yandex_upload(url_upload, picture, file_name):
    ###
    logger.info(f"Пробуем загрузить файл '{file_name}'")
    try:
        upload_response = requests.put(url_upload, data=picture, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка загрузки файла: {error}")
        raise Exception(f"Ошибка загрузки файла '{file_name}' : {error}")
    if upload_response.status_code == 201:
        logger.info(f"Файл '{file_name}' успешно загружен")
        return True
    logger.error(
        f"Ошибка загрузки файла '{file_name}': "
        f"код {upload_response.status_code}: {upload_response.text}"
    )
    raise Exception(
    f"Ошибка загрузки файла '{file_name}': "
    f"код {upload_response.status_code}"
    )