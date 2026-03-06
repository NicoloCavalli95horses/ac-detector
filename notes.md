`python -m venv .venv`: create virtual env to isolate Python dependencies in this project, making them separated from the rest of the system

`source .venv/bin/activate`: activate the virtual env

`pip freeze > requirements.txt`: generate file of required dependencies (sort of package.json)