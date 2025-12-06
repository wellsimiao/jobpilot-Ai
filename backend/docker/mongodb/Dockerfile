FROM python:3.11-slim

# Define o diretório de trabalho no container
WORKDIR /app

# Copia os arquivos do projeto
COPY ./app /app/app
COPY ./requirements.txt /app/

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Expõe a porta aplicação
EXPOSE 8000

# Comando para rodar a aplicação
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
