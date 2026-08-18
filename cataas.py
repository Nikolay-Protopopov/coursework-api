import requests
from logger import logger
CATAAS_URL = "https://cataas.com/cat/cute/says/"
def cat_picture(text_input):
    """Получает изображение CATAAS и возвращает его байты и имя файла."""
    try:
        logger.info("Запрос изображения CATAAS")
        result = requests.get(CATAAS_URL + text_input, timeout=10)
    except requests.exceptions.RequestException as error:
        logger.error(f"Ошибка запроса CATAAS: {error}")
        raise Exception(f"Ошибка запроса CATAAS: {error}")
    if result.status_code == 200:
        extension = result.headers["Content-Type"].split("/")[1]
        file_name =  f"{text_input.strip()}.{extension}"
        logger.info(f"Изображение CATAAS получено: {file_name}")
        return result.content, file_name
    logger.error(f"CATAAS вернул код {result.status_code}")
    raise Exception(f'error code {result.status_code}')