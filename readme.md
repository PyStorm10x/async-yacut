<div align="center">

# 🔗 YaCut

**Сервис укорачивания ссылок с асинхронной загрузкой файлов на Яндекс Диск**

Учебный проект Яндекс Практикума · курс «Python-разработчик»

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)](https://www.python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-green?logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![aiohttp](https://img.shields.io/badge/aiohttp-async-orange?logo=aiohttp&logoColor=white)](https://docs.aiohttp.org)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey?logo=sqlite&logoColor=white)](https://www.sqlite.org)
[![Tests](https://img.shields.io/badge/pytest-35%20passed-brightgreen?logo=pytest&logoColor=white)](https://docs.pytest.org)

</div>

---

## 📖 О проекте

YaCut — сервис укорачивания ссылок. Он ассоциирует длинную пользовательскую
ссылку с короткой, которую предлагает сам пользователь или генерирует сервис.
Дополнительная функция — асинхронная загрузка нескольких файлов на
Яндекс Диск с выдачей коротких ссылок для их скачивания.

## ✨ Возможности

| Страница | Адрес | Что делает |
|---|---|---|
| 🏠 Главная | `/` | Преобразует длинные ссылки в короткие. Свой вариант — до 16 символов (латиница и цифры); если не указан, сервис генерирует шестисимвольный идентификатор |
| ↪️ Переадресация | `/<short_id>` | Ведёт на оригинальный адрес, а для файлов с Диска — на скачивание |
| 📁 Загрузка файлов | `/files` | Асинхронная загрузка нескольких файлов на Яндекс Диск (`aiohttp`); в таблице под формой — имена файлов и короткие ссылки |

## 🔌 API

Сервис обслуживает два эндпоинта, доступных всем желающим:

| Метод | Эндпоинт | Описание |
|---|---|---|
| `POST` | `/api/id/` | Создание короткой ссылки |
| `GET` | `/api/id/<short_id>/` | Получение оригинальной ссылки по идентификатору |

Полная спецификация — в [`openapi.yml`](openapi.yml)
(удобно смотреть в [Swagger Editor](https://editor.swagger.io/)).
Коллекция запросов для Postman — в директории [`postman_collection`](postman_collection).

## 🛠 Стек технологий

- **Python 3.12**
- **Flask** + **Flask-SQLAlchemy** + **Flask-WTF**
- **aiohttp** — асинхронные запросы к API Яндекс Диска
- **SQLite** — база данных на этапе разработки
- **Jinja2** — шаблоны с кастомными страницами ошибок (404, 500)

## 🚀 Запуск проекта

**1. Клонируйте репозиторий и создайте виртуальное окружение**

```bash
git clone https://github.com/<ваш-логин>/yacut.git
cd yacut
python -m venv venv
source venv/bin/activate        # Linux/macOS
source venv/Scripts/activate    # Windows (Git Bash)
```

**2. Установите зависимости**

```bash
pip install -r requirements.txt
```

**3. Настройте переменные окружения**

Создайте файл `.env` в корне проекта (образец — `.env.example`):

```env
FLASK_APP=yacut
DB=sqlite:///db.sqlite3
DISK_TOKEN=<ваш OAuth-токен Яндекс Диска>
SECRET_KEY=<секретный ключ Flask>
```

**4. Запустите сервер**

```bash
flask run
```

Сервис доступен по адресу `http://127.0.0.1:5000`.

## 🔑 Как получить токен Яндекс Диска

1. Создайте приложение на [Яндекс OAuth](https://oauth.yandex.ru/).
2. Выдайте права `cloud_api:disk.app_folder` (доступ к папке приложения)
   и `cloud_api:disk.info`.
3. Получите OAuth-токен и вставьте его в `.env`.

Загруженные файлы размещаются в папке приложения на Диске (путь `app:/`).
Каждому имени файла присваивается случайный префикс, чтобы одноимённые
файлы не перезаписывали друг друга.

## 🧪 Тесты

```bash
pytest -qq
```

**35 тестов, все зелёные** ✅

## 📂 Структура проекта

```text
yacut/
├── yacut/                  # пакет приложения
|   |── templates/              # шаблоны страниц и страниц ошибок
|   ├── static/                 # статика проекта
│   ├── __init__.py         # фабрика приложения create_app()
│   ├── models.py           # модель URLMap
│   ├── views.py            # view-функции (главная, файлы, переадресация)
│   ├── api_views.py        # API-эндпоинты
│   ├── forms.py            # формы WTForms с валидаторами
│   ├── yandex_disk.py      # асинхронный клиент API Яндекс Диска
│   └── error_handlers.py   # обработчики ошибок UI и API
├── settings.py             # конфигурация из переменных окружения
├── tests/                  # тесты pytest + мок-сервер Яндекс Диска
├── postman_collection/     # коллекция запросов Postman
├── openapi.yml             # спецификация API
├── requirements.txt        # зависимости
└── .env.example            # образец переменных окружения
```

## 👤 Автор

[Станислав](https://github.com/pystorm10x)
