# Another Todo

это еще один таск трекер только бесплатновый и кроссплатформенный. Сделан трудом человека без использования вайб кодинга. Позже здесь будет дизайн документ проекта и оформление. А сейчас вот :)

## Запуск бекенда локально без докера(пока не работает на windows linux не протестирован)

```bash
cd backend
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Linux:

```bash
source .venv/bin/activate
```

После входа в виртуальное окружение:

```bash
pip install -r requirements.txt
python -m uvicorn app:app --host=0.0.0.0 --port=8000 --reload
```

## Запуск бекенда с докером

```bash
cd backend
docker compose up --build
```

[Страница с документацией проекта](http://localhost:8000/docs)

[Главная страница](http://localhost:8000/)
