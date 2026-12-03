import random
import string
from http import HTTPStatus

import aiohttp
from flask import current_app

API_HOST = 'https://cloud-api.yandex.net/v1/disk'
UPLOAD_DIR = 'app:/'

GET_UPLOAD_LINK_ERROR = 'Не удалось получить ссылку загрузки'
GET_DOWNLOAD_LINK_ERROR = 'Не удалось получить ссылку скачивания'


class DiskAPIError(Exception):
    pass


def _headers():
    return {'Authorization': f"OAuth {current_app.config['DISK_TOKEN']}"}


async def _json_response(response, context):
    data = await response.json()
    if response.status >= HTTPStatus.BAD_REQUEST:
        raise DiskAPIError(data.get('message', context))
    return data


async def upload_files(files):
    """Асинхронно загружает файлы на Диск и возвращает пары
    (имя файла, ссылка для скачивания)."""
    headers = _headers()
    results = []
    async with aiohttp.ClientSession() as session:
        for file in files:
            prefix = ''.join(
                random.choices(string.ascii_letters + string.digits, k=8)
            )
            path = f'{UPLOAD_DIR}{prefix}_{file.filename}'

            async with session.get(
                f'{API_HOST}/resources/upload',
                params={'path': path},
                headers=headers,
            ) as response:
                upload_link = (
                    await _json_response(response, GET_UPLOAD_LINK_ERROR)
                )['href']

            async with session.put(
                upload_link, data=file.stream.read()
            ) as response:
                if response.status >= HTTPStatus.BAD_REQUEST:
                    raise DiskAPIError(f'Файл {file.filename} не загружен')

            async with session.get(
                f'{API_HOST}/resources/download',
                params={'path': path},
                headers=headers,
            ) as response:
                download_link = (
                    await _json_response(response, GET_DOWNLOAD_LINK_ERROR)
                )['href']

            results.append((file.filename, download_link))
    return results
