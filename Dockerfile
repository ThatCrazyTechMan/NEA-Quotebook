FROM postgres:18-alpine

RUN apk add --no-cache python3 py3-pip \
 && adduser -S -H -s /sbin/nologin appuser


RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
 && rm /tmp/requirements.txt


WORKDIR /app/NEA-Quotebook
COPY python/ /app/NEA-Quotebook/ 

COPY entrypoint.sh /usr/local/bin/start.sh
RUN chmod +x /usr/local/bin/start.sh


ENV POSTGRES_USER=quotebook \
    POSTGRES_PASSWORD=changeme \
    POSTGRES_DB=quotebook
ENV DATABASE_URL="postgresql+psycopg://quotebook:changeme@localhost:5432/quotebook"


ENV APP_CMD="uvicorn main:app --host 0.0.0.0 --port 8000"


EXPOSE 8000
VOLUME /var/lib/postgresql

COPY python/SQL/*.sql /docker-entrypoint-initdb.d/

ENTRYPOINT ["start.sh"]
