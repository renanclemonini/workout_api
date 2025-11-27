FROM python:3.12-slim

WORKDIR /app

RUN pip install poetry

COPY pyproject.toml poetry.lock* ./

RUN poetry config virtualenvs.create false

RUN poetry install --no-interaction --no-ansi --no-root

COPY . .

# ✅ Torna o entrypoint executável
RUN chmod +x entrypoint.sh

EXPOSE 8000

# ✅ Usa o entrypoint
ENTRYPOINT ["./entrypoint.sh"]