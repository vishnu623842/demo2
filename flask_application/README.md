# Flask Starter Application

## Setup

```powershell
cd c:\app\flask_application
pip install -r requirements.txt
```

## Run the Server

```powershell
python app.py
```

Or with the Flask CLI:

```powershell
flask --app app run --debug
```

Then open `http://127.0.0.1:5000` in your browser.

## Run Tests

```powershell
python -m unittest discover -s tests -v
```
