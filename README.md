# AskPupkin — Q&A Service

## ДЗ1: Статическая вёрстка
Файлы в `public/`. Открыть `public/index.html` в браузере.

## ДЗ2+ДЗ3: Django

### Страницы
| URL | Описание |
|-----|----------|
| `/` | Новые вопросы |
| `/hot/` | Популярные вопросы |
| `/tag/<name>/` | Вопросы по тегу |
| `/question/<id>/` | Страница вопроса |
| `/ask/` | Создание вопроса |
| `/login/` | Вход |
| `/signup/` | Регистрация |
| `/profile/` | Профиль |
| `/admin/` | Админка |

### Запуск
```bash
python3 -m venv venv
source venv/bin/activate       # Linux/Mac
# venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Наполнение данными
```bash
python manage.py fill_db 10    # 10 users, 100 questions, 1000 answers
```
