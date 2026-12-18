import os
import sys
import logging
import psycopg2
from flask import Flask

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('db-tester')

log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)

@app.route('/healthz')
def healthz():
    return "OK", 200

@app.route('/')
def check_db():
    db_host = os.environ.get('host')
    db_port = os.environ.get('port', '5432')
    db_user = os.environ.get('username')
    db_pass = os.environ.get('password')
    logger.info(f"Verificando conexion a la base de datos {db_host}")
    try:
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_pass,
            dbname="example_dev",
            connect_timeout=3
        )
        conn.close()
        return """
        <div style='text-align:center; margin-top:10%; font-family:Arial, sans-serif;'>
            <h1 style='color:#2ecc71;'>✅ [ÉXITO] Conexión Híbrida Establecida</h1>
            <p style='font-size:18px;'>El Pod con SG dedicado ha alcanzado la base de datos de AWS de forma segura.</p>
        </div>
        """
    except Exception as e:
        return f"""
        <div style='text-align:center; margin-top:10%; font-family:Arial, sans-serif;'>
            <h1 style='color:#e74c3c;'>❌ [FALLO] Conexión Interrumpida</h1>
            <p style='font-size:18px; color:#c0392b;'>Detalle: {str(e)}</p>
        </div>
        """, 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)