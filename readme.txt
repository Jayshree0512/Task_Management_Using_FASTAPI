python3 -m venv env
source env/bin/activate

pip3 install "fastapi[standard]"
pip3 install "psycopg[binary]"
fastapi dev main.py