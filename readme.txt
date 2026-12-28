python3 -m venv env
source env/bin/activate

pip3 install "fastapi[standard]"
pip3 install "psycopg[binary]"
pip3 install fastapi-mail
fastapi dev main.py
