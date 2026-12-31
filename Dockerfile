FROM node:24-slim AS npm
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends nodejs && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=npm /app/node_modules /app/node_modules
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
ENV GOLE_MAX_DECIMAL_CHARS=10000
ENV GOLE_MAX_GOLE_CHARS=10000
ENV GOLE_MAX_SVG_WIDTH=4096
ENV GOLE_MAX_SVG_HEIGHT=4096
CMD ["python", "-m", "gole_tools.server"]
