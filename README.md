# AskPupkin — Q&A Service

## ДЗ1: Статическая вёрстка

Файлы в папке `public/`. Открыть `public/index.html` в браузере.

## ДЗ2: Django

### Страницы

| URL | Описание |
|-----|----------|
| `/` | Главная — список новых вопросов |
| `/hot/` | Список популярных вопросов |
| `/tag/<tag_name>/` | Вопросы по тегу |
| `/question/<id>/` | Страница одного вопроса |
| `/ask/` | Форма создания вопроса |
| `/login/` | Форма входа |
| `/signup/` | Форма регистрации |
| `/profile/` | Редактирование профиля |

### Запуск

```bash
python3 -m venv venv
source venv/bin/activate       # Linux/Mac
# venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py runserver
```

Перейти на http://localhost:8000
