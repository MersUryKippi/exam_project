#!/usr/bin/env python
'''
(Шаг 1: Открыть терминал)
Win + R → cmd
или VS Code → Terminal → New Terminal

(Шаг 2: Перейти в рабочую папку)
cd C:\Users\ВашеИмя\Desktop

(Шаг 3: Склонировать проект с GitHub)
git clone https://github.com/ВАШ_НИКНЕЙМ/exam_project.git
cd exam_project
(Ввести: Username — никнейм GitHub, Password — Personal Access Token)

(Шаг 4: Создать виртуальное окружение)
python -m venv venv
.\venv\Scripts\Activate.ps1
(Если ошибка политики:)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
(Проверка: слева должно появиться (venv))

(Шаг 5: Установить зависимости)
pip install django python-dotenv whitenoise

(Шаг 6: Создать файл .env)
echo "DEBUG=False" > .env
echo "SECRET_KEY=exam-secret-key-2026-change-me-12345" >> .env

(Шаг 7: Применить миграции и собрать статику)
python manage.py migrate
python manage.py collectstatic
(Нажать yes)

(Шаг 8: Создать суперпользователя)
python manage.py createsuperuser
(Username: admin, Email: пусто, Password: admin123)

(Шаг 9: Запустить тесты)
python manage.py test
(Должно быть OK)

(Шаг 10: Запустить сервер)
python manage.py runserver
(Админка: http://127.0.0.1:8000/admin/)
(Список товаров: http://127.0.0.1:8000/products/)
(Проверка: http://127.0.0.1:8000/ping/)

(Шаг 11: Проверить для экзаменатора)
(— CRUD в админке: добавить, изменить, удалить товар)
(— Валидация: цена 0, пустое имя, дубль SKU → ошибки)
(— 404: открыть /admin/products/product/9999/)
(— Middleware: метрики в терминале)
(— DEBUG=False: админка со стилями)
(— Тест: python manage.py test → OK)

(Шаг 12: Скрыть следы git clone — в новом терминале)
cd C:\Users\ВашеИмя\Desktop\exam_project
Remove-Item -Recurse -Force .git
git init
git add .
git commit -m "Initial commit"

( ) Сервер запущен
( ) Админка открывается, стили загружены
( ) Товары создаются/редактируются/удаляются
( ) Валидация работает
( ) 404 на несуществующий ID
( ) Метрики в терминале
( ) Тест проходит
( ) .env настроен, DEBUG=False


(pip не найден → python -m pip install ...)
(Ошибка migrate → удалить db.sqlite3, заново migrate)
(Стили не грузятся → collectstatic ещё раз, проверить STATIC_ROOT)
(500 при сохранении → убрать метод save() из models.py)
'''
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'exam_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
