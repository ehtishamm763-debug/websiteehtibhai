# EHTI BHAI Website

Production-ready single-page website for `ehtibhai.com` with a working contact form backend.

## Run locally

1. Copy `.env.example` to `.env`.
2. Put the Gmail app password in `SMTP_PASSWORD`.
3. Start the server:

```powershell
python app.py
```

4. Open `http://127.0.0.1:8000`.

The frontend posts to `/api/contact`; the Python backend sends the request through Gmail SMTP. Keep `.env` private and never upload it to public hosting or GitHub.
