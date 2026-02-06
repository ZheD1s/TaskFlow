# TaskFlow

Простой интерактивный ToDo-проект на Django.

## Функционал

- Создание задач через AJAX без перезагрузки страницы  
- Редактирование задач на месте (inline edit) через AJAX  
- Удаление задач через AJAX  
- Красивый интерфейс с CSS

## Стек технологий

- Python 3.x  
- Django 4.x  
- HTML/CSS + Vanilla JS (AJAX)  

## Запуск проекта локально

1. Клонируйте репозиторий:  
   `git clone https://github.com/ZheD1s/TaskFlow.git`

2. Перейдите в папку проекта:  
   `cd TaskFlow`

3. Создайте виртуальное окружение:  
   `python -m venv .venv`

4. Активируйте его:  
   Windows PowerShell: `.\.venv\Scripts\Activate.ps1`  
   Linux/macOS: `source .venv/bin/activate`

5. Установите зависимости:  
   `pip install -r requirements.txt`

6. Запустите сервер:  
   `python manage.py runserver`

7. Откройте браузер:  
   `http://127.0.0.1:8000/`
