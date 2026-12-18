FROM python:3.11-alpine

# Crear un usuario no root por seguridad
RUN addgroup -g 10001 appgroup && \
    adduser -u 10001 -G appgroup -D appuser

WORKDIR /app

# Instalar las dependencias de Python directamente en la imagen
RUN pip install --no-cache-dir flask psycopg2-binary

# Copiar el código fuente de la aplicación al contenedor
COPY app.py /app/app.py

# Ajustar permisos y cambiar al usuario no privilegiado
RUN chown -R appuser:appgroup /app
USER 10001

EXPOSE 8080

# Definir el Entrypoint base y el script por defecto
ENTRYPOINT ["python"]
CMD ["app.py"]