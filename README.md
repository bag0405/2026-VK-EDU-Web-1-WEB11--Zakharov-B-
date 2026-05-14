# AskPupkin - Q&A Service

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
| `/ask/` | Создание вопроса (только авторизованным) |
| `/login/` | Вход |
| `/signup/` | Регистрация |
| `/profile/` | Редактирование профиля (только авторизованным) |
| `/logout/` | Выход (POST) |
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

## ДЗ4: Авторизация и формы

### Авторизация
- Регистрация (`/signup/`) - создаёт `User` + связанный `Profile`, валидирует пароль через `AUTH_PASSWORD_VALIDATORS`
- Вход (`/login/`) - аутентификация по логину/паролю, поддержка `?next=` с защитой от open redirect
- Выход (`/logout/`) - POST-запрос, возвращает пользователя на текущую страницу
- Профиль (`/profile/`) - редактирование username и email, доступно только авторизованным

### Формы
- Добавление вопроса (`/ask/`) - `ModelForm`, теги через запятую (до 5 штук), редирект на страницу вопроса после создания
- Добавление ответа (страница вопроса) - `ModelForm`, редирект на нужную страницу пагинации с якорем `#answer-{id}`

### Состояние неавторизованного пользователя
- Кнопка ASK в шапке задизейблена с подсказкой
- Кнопки голосования задизейблены с подсказкой
- Форма ответа заменена на задизейбленное поле со ссылкой на логин
- `/ask/` и `/profile/` защищены `@login_required` - редирект на `/login/?next=...`
