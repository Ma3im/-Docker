# Практическая работа: Docker + Python (FastAPI) + PostgreSQL

Мини-система «список задач»: **API** в отдельном контейнере, **PostgreSQL** в отдельном контейнере, общая **bridge-сеть** в Docker Compose. Снаружи хоста открыт только порт **API**; у базы **нет** `ports` (нет port forwarding на хост).

## Структура

```
├── app/                 # веб-приложение
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/             # пакет с кодом
├── db/
│   └── init.sql         # схема БД (монтируется в postgres)
├── docker-compose.yml
├── app.env.example
├── postgres.env.example
└── README.md
```

## Быстрый старт

1. Скопируйте примеры переменных окружения и при необходимости смените пароль **одинаково** в обоих файлах.

   CMD:

   ```bat
   copy postgres.env.example postgres.env
   copy app.env.example app.env
   ```

   PowerShell:

   ```powershell
   Copy-Item postgres.env.example postgres.env -Force
   Copy-Item app.env.example app.env -Force
   ```

   Значения `POSTGRES_USER`, `POSTGRES_DB`, `POSTGRES_PASSWORD` должны соответствовать `DATABASE_USER`, `DATABASE_NAME`, `DATABASE_PASSWORD` в `app.env`.

2. Сборка и запуск:

   ```bash
   docker compose up --build
   ```

3. Проверка:

   - Здоровье: `http://localhost:8000/health`
   - Документация API: `http://localhost:8000/docs`

## Примеры запросов (curl)

Создать задачу:

```bash
curl -s -X POST http://localhost:8000/todos ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Купить молоко\",\"priority\":1,\"done\":false}"
```

Список:

```bash
curl -s http://localhost:8000/todos
```

Изменить (подставьте `id`):

```bash
curl -s -X PUT http://localhost:8000/todos/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"done\":true}"
```

Удалить:

```bash
curl -s -X DELETE http://localhost:8000/todos/1
```

В PowerShell для многострочного JSON удобнее использовать одинарные кавычки снаружи или файл.

## Остановка и данные

```bash
docker compose down
```

Том `postgres_data` сохраняет данные БД между перезапусками. Полное удаление тома:

```bash
docker compose down -v
```

## Соответствие требованиям задания

| Требование | Как сделано |
|------------|-------------|
| Отдельные контейнеры для приложения и БД | Сервисы `api` и `db` |
| Docker-сеть | `networks: app_net` (bridge) |
| CRUD по HTTP | `/todos` |
| Сборка на любом ПК | `pip install` и копирование кода в `app/Dockerfile` |
| БД без доступа с хоста | У `db` нет секции `ports` |
| Volume у БД | `postgres_data` |
| Секреты не в Dockerfile / не зашиты в compose | `env_file`: `postgres.env`, `app.env` (в `.gitignore`) |
| `.gitignore` | Есть |

## Термины (кратко для защиты)

- **Образ (image)** — шаблон слоёв файловой системы и метаданных для запуска контейнера.
- **Контейнер** — запущенный изоляционный процесс на основе образа.
- **Context** — каталог, который Docker отправляет демону при `docker build` (у нас `./app`).
- **RUN / CMD / ENTRYPOINT** — `RUN` выполняется при сборке образа; `CMD`/`ENTRYPOINT` задают процесс по умолчанию при старте контейнера (у нас `CMD` с `uvicorn`).
- **Port forwarding** — публикация порта контейнера на хост (`ports` у `api`); у `db` её нет.
- **Volume** — именованное хранилище данных вне слоя контейнера (`postgres_data`).
- **Bridge** — виртуальная сеть по умолчанию, в которой контейнеры видят друг друга по имени сервиса (`db` для приложения).
