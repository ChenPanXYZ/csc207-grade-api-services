Python version: 3.10
- Run `pip install -r requirements.txt` to install all required packages.
- Run `cp config.py.sample config.py`, and provide local secrets in the config.py.
- Run `python3 app.py` to start the api services

## Render

Do not commit `config.py`. Add these Render environment variables instead:

- `MONGO_DB_CONNECTION_STRING`
- `SUPER_TOKEN`
- `MONGO_DB_NAME` (optional, defaults to `grade-apis-2026-summer`)
- `APIS_WITHOUT_TOKENS` (optional comma-separated list)

Deploy as a Render Web Service using the Free instance type.

- Build Command: `pip install -r requirements.txt`
- Start Command: `sh start.sh`

If you create the service from `render.yaml`, Render will prompt you for
`MONGO_DB_CONNECTION_STRING` and `SUPER_TOKEN`.
