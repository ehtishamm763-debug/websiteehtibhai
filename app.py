from email.message import EmailMessage
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import smtplib
import ssl
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MAX_BODY_BYTES = 32_768


def load_env_file() -> None:
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def required_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing {name}. Add it to .env or your hosting environment.")
    return value


def clean(value: object, limit: int = 1200) -> str:
    if not isinstance(value, str):
        return ""
    return value.replace("\r", " ").strip()[:limit]


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.send_header("Cache-Control", "no-store" if self.path.startswith("/api/") else "public, max-age=300")
        super().end_headers()

    def do_POST(self):
        if self.path != "/api/contact":
            self.send_json({"ok": False, "error": "Not found"}, 404)
            return

        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0 or length > MAX_BODY_BYTES:
            self.send_json({"ok": False, "error": "Invalid request size."}, 413)
            return

        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except json.JSONDecodeError:
            self.send_json({"ok": False, "error": "Invalid JSON."}, 400)
            return

        if clean(payload.get("website")):
            self.send_json({"ok": True})
            return

        name = clean(payload.get("name"), 120)
        email = clean(payload.get("email"), 200)
        phone = clean(payload.get("phone"), 80)
        business = clean(payload.get("business"), 200)
        message = clean(payload.get("message"), 4000)

        if not name or not email or not message or "@" not in email:
            self.send_json({"ok": False, "error": "Please complete name, email, and message."}, 400)
            return

        try:
            send_contact_email(name, email, phone, business, message)
        except Exception as exc:
            print(f"Email send failed: {exc}")
            self.send_json({"ok": False, "error": "Email could not be sent. Please email directly."}, 500)
            return

        self.send_json({"ok": True})

    def do_GET(self):
        if self.path == "/api/health":
            self.send_json({"ok": True, "service": "ehtibhai.com"})
            return
        super().do_GET()

    def send_json(self, payload: dict, status: int = 200):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def send_contact_email(name: str, email: str, phone: str, business: str, message: str) -> None:
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "465"))
    smtp_user = required_env("SMTP_USER")
    smtp_password = required_env("SMTP_PASSWORD")
    recipient = os.environ.get("CONTACT_TO", smtp_user)

    body = f"""New strategy call request from ehtibhai.com

Name: {name}
Email: {email}
Phone: {phone or "-"}
Business / Website: {business or "-"}

Message:
{message}
"""

    msg = EmailMessage()
    msg["Subject"] = f"New EHTI BHAI website lead: {name}"
    msg["From"] = smtp_user
    msg["To"] = recipient
    msg["Reply-To"] = email
    msg.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_host, smtp_port, context=context, timeout=20) as server:
        server.login(smtp_user, smtp_password)
        server.send_message(msg)


if __name__ == "__main__":
    load_env_file()
    port = int(os.environ.get("PORT", "8000"))
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"EHTI BHAI website running at http://127.0.0.1:{port}")
    server.serve_forever()
