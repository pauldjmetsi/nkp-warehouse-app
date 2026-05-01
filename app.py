import os
from flask import Flask

app = Flask(__name__)

# These variables will be pulled from the environment
DB_URL = os.getenv('DATABASE_URL', 'localhost:5432')
API_KEY = os.getenv('WAREHOUSE_API_KEY', 'default_insecure_key')

@app.route('/')
def index():
    return f"Connected to: {DB_URL} | API Auth: {'Authenticated' if API_KEY != 'default_insecure_key' else 'FAILED'}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)