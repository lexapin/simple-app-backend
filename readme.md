# Create and activate enviroment for application
```shell
python3.12 -m venv .env
source ./env/bin/activate
```

# Install requirements
```shell
pip install -r requirements.txt
```

# Run application
```shell
uvicorn main:app --reload
```