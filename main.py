"""
main.py - пример использования PostgresDriver для работы с users и orders
"""
import os
import sys
from dotenv import load_dotenv

if sys.platform == "win32":
    postgres_paths = [
        r"C:\Program Files\PostgreSQL\17\bin",
        r"C:\Program Files\PostgreSQL\16\bin",
        r"C:\Program Files\PostgreSQL\15\bin",
        r"C:\Program Files\PostgreSQL\14\bin",
        r"C:\Program Files\PostgreSQL\13\bin",
    ]
    
    for postgres_bin in postgres_paths:
        if os.path.exists(postgres_bin):
            os.environ["PATH"] = postgres_bin + os.pathsep + os.environ.get("PATH", "")
            try:
                os.add_dll_directory(postgres_bin)
            except (AttributeError, OSError):
                pass
            break

from postgres_driver import PostgresDriver
import psycopg
from psycopg import errors

load_dotenv()

driver = None

try:
    print("=" * 80)
    print("Работа с базой данных PostgreSQL")
    print("=" * 80)
    
    driver = PostgresDriver()
    print(f"[OK] Драйвер инициализирован для базы '{driver.db_name}'")
    
    print("\n1. Создание таблиц...")
    driver.create_tables()
    print("[OK] Таблицы users и orders созданы")
    
    print("\n2. Добавление пользователей...")
    user_ids = []
    
    users_data = [
        ('Иван Иванов', 30),
        ('Петр Петров', 25),
        ('Мария Сидорова', 28)
    ]
    
    for name, age in users_data:
        user_id = driver.add_user(name, age)
        user_ids.append(user_id)
        print(f"   [OK] Добавлен пользователь: {name} (ID: {user_id})")
    
    print(f"[OK] Всего добавлено пользователей: {len(user_ids)}")
    
    print("\n3. Добавление заказов...")
    
    orders_data = [
        (user_ids[0], 1250.50),
        (user_ids[0], 750.25),
        (user_ids[1], 500.00),
        (user_ids[2], 3200.75),
    ]
    
    for user_id, amount in orders_data:
        order_id = driver.add_order(user_id, amount)
        print(f"   [OK] Добавлен заказ: ID={order_id}, user_id={user_id}, amount={amount}")
    
    print(f"[OK] Всего добавлено заказов: {len(orders_data)}")
    
    print("\n4. Агрегирующий запрос: сумма заказов по каждому пользователю")
    print("   (LEFT JOIN, сортировка по сумме по убыванию)")
    print("-" * 80)
    
    user_totals = driver.get_user_totals()
    
    print("\n" + "=" * 80)
    print("Результат: Сумма заказов по пользователям")
    print("=" * 80)
    
    if user_totals:
        for name, total in user_totals:
            total_str = f"{total:.2f}" if total else "0.00"
            print(f"{name:30} — {total_str:>10}")
        
        print("=" * 80)
        print(f"Всего пользователей: {len(user_totals)}")
    else:
        print("Нет данных")
        print("=" * 80)
    
    print("\n[SUCCESS] Все операции выполнены успешно!")
    
except errors.OperationalError as e:
    print(f"\n[ERROR] Ошибка подключения к базе данных: {e}")
    print("\nПроверьте:")
    print("1. Запущен ли сервер PostgreSQL")
    print("2. Правильность параметров подключения в .env файле")
    print("3. Существует ли база данных 'test'")
    
except errors.IntegrityError as e:
    print(f"\n[ERROR] Ошибка целостности данных: {e}")
    
except errors.ProgrammingError as e:
    print(f"\n[ERROR] Ошибка выполнения SQL запроса: {e}")
    
except errors.Error as e:
    print(f"\n[ERROR] Ошибка PostgreSQL: {e}")
    
except Exception as e:
    print(f"\n[ERROR] Неожиданная ошибка: {e}")
    import traceback
    traceback.print_exc()
    
finally:
    print("\n[INFO] Работа завершена")
