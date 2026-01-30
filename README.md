# PostgreSQL Driver Project

Проект для работы с PostgreSQL базой данных через psycopg.

## Требования

- Python 3.12+
- PostgreSQL сервер
- Установленные клиентские библиотеки PostgreSQL

## Установка

1. Создайте виртуальное окружение:
```bash
python -m venv venv
```

2. Активируйте виртуальное окружение:
```bash
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Windows (CMD)
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

5. Отредактируйте `.env` и укажите параметры подключения к вашей базе данных.

## Запуск

Если Python в PATH:
```bash
python main.py
```

Если Python не в PATH, используйте полный путь:
```bash
# Windows
.\venv\bin\python.exe main.py

# Linux/Mac
./venv/bin/python main.py
```

Или активируйте venv и запустите:
```bash
python main.py
```

## Структура проекта

- `main.py` - основной файл с примером использования
- `postgres_driver.py` - класс драйвера для работы с БД
- `requirements.txt` - зависимости проекта
- `.env.example` - пример файла с переменными окружения

## Описание

Проект демонстрирует:
- Подключение к PostgreSQL через psycopg
- Создание таблиц users и orders
- Добавление данных через параметризованные запросы
- Использование транзакций
- Агрегирующий запрос с LEFT JOIN и SUM
- Обработку исключений
