#FROM python:3.14.6-slim
#COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/
#WORKDIR /code
#ENV PATH="/code/.venv/bin:$PATH"      uv run
#COPY pyproject.toml .python-version uv.lock ./

#RUN uv sync --locked
#RUN pip install pandas pyarrow


#COPY pipeline.py .
#ENTRYPOINT ["uv", "run","python", "pipeline.py"]

docker run -it --rm '
    -e POSTGRES_USER="root" '
    -e POSTGRES_PASSWORD="root" '
    -e POSTGRES_DB="ny_taxi" '
    -v ny_taxi_postgres_data:/var/lib/postgresqul '
    -p 5432:5432 '
    postgres:18 



docker run -d --name postgres `
  -e POSTGRES_USER=root `
  -e POSTGRES_PASSWORD=root `
  -e POSTGRES_DB=ny_taxi `
  -p 5432:5432 `
  postgres:18