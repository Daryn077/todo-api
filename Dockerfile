# 1. Берём готовый образ, в котором уже есть Python
FROM python:3.12-slim

# 2. Рабочая папка внутри контейнера (как cd)
WORKDIR /app

# 3. Копируем список библиотек и устанавливаем их
COPY requirements.txt .
RUN pip install -r requirements.txt

# 4. Копируем весь наш код
COPY . .

# 5. Команда, которая выполнится при запуске контейнера
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]