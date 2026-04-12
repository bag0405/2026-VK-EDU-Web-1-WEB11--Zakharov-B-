# AskPupkin — Q&A Service

Статическая верстка сайта вопросов и ответов.

## Как открыть

1. Открыть файл `public/index.html` в браузере.
2. Либо запустить через любой локальный сервер, например:
   ```
   cd public
   python3 -m http.server 8000
   ```
   и перейти на `http://localhost:8000`

## Страницы

| Файл | Описание |
|------|----------|
| `public/base.html` | Базовый шаблон (layout) |
| `public/index.html` | Главная — список вопросов |
| `public/question.html` | Страница одного вопроса с ответами |

## Структура проекта

```
public/
├── base.html
├── index.html
├── question.html
└── static/
    ├── css/
    │   ├── bootstrap.min.css
    │   └── style.css
    ├── js/
    │   └── bootstrap.bundle.min.js
    └── img/
        └── favicon.svg
```
