FROM python:3.12.1-slim

# 🎯 1. 'uv' ටූල් එක කන්ටේනර් එක ඇතුළට ගන්න ලයින් එක (මෙන්න මේක අනිවාර්යයි!)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN pip install pandas pyarrow

WORKDIR /code

# 🎯 2. ENV එකේ spaces අයින් කරලා නිවැරදිව ලිව්වා
ENV PATH="/code/.venv/bin:$PATH"

COPY pyproject.toml uv.lock ./

# 🎯 3. 'sync' සහ '--locked' අතර හිස්තැනක් (space) තිබ්බා
RUN uv sync --locked

#COPY pipeline.py .
#ENTRYPOINT ["python", "pipeline.py"]