from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from jinja2 import Environment, FileSystemLoader, select_autoescape
import os
from utilities.currencies_api import get_currencies
from models.author import Author
from models.app import App as MyApp
from models.user import User
from models.currency import Currency

templates_path = os.path.join(os.path.dirname(__file__), "templates")
env = Environment(
    loader=FileSystemLoader(templates_path),
    autoescape=select_autoescape()
)

main_author = Author(name="Цыганов Аркадий", group="P3120")
app_info = MyApp(name="Курсы Валют", version="1.0", author=main_author)

user_subscriptions = {
    1: ["USD"],
    2: ["GBP","JPY"]
}

users = [
    User(user_id=1, name="Ваня"),
    User(user_id=2, name="Петя"),
]

class SimpleHandler(BaseHTTPRequestHandler):
    def send_html(self, html, status=200):
        self.send_response(status)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)
        try:
            if path == "/":
                template = env.get_template("index.html")
                html = template.render(myapp=app_info.name, author_name=main_author.name, group=main_author.group,
                                       navigation=[{'caption':'Главная','href':'/'},{'caption':'Пользователи','href':'/users'},{'caption':'Валюты','href':'/currencies'}])
                self.send_html(html)
            elif path == "/author":
                template = env.get_template("author.html")
                html = template.render(author=main_author)
                self.send_html(html)
            elif path == "/users":
                template = env.get_template("users.html")
                html = template.render(users=users)
                self.send_html(html)
            elif path == "/user":
                uid = qs.get("id", [None])[0]
                if uid is None:
                    self.send_html("Missing id parameter", status=400)
                    return
                try:
                    uid = int(uid)
                except ValueError:
                    self.send_html("Invalid id", status=400)
                    return
                user = next((u for u in users if u.id == uid), None)
                if user is None:
                    self.send_html("User not found", status=404)
                    return
                template = env.get_template("user.html")
                html = template.render(
                    user=user,
                    subscriptions=user_subscriptions.get(uid, [])
                )
                self.send_html(html)
            elif path == "/subscribe":
                uid = int(qs.get("user", [0])[0])
                code = qs.get("code", [""])[0]

                if uid not in user_subscriptions:
                    user_subscriptions[uid] = []

                if code not in user_subscriptions[uid]:
                    user_subscriptions[uid].append(code)

                self.send_response(302)
                self.send_header("Location", f"/user?id={uid}")
                self.end_headers()
            elif path == "/unsubscribe":
                uid = int(qs.get("user", [0])[0])
                code = qs.get("code", [""])[0]

                if uid in user_subscriptions and code in user_subscriptions[uid]:
                    user_subscriptions[uid].remove(code)

                self.send_response(302)
                self.send_header("Location", f"/user?id={uid}")
                self.end_headers()
            elif path == "/currencies":
                codes = ["USD","EUR","GBP","JPY"]
                try:
                    data = get_currencies(codes)
                    currencies = []
                    for code in codes:
                        val = data.get(code)
                        if isinstance(val, (int,float)):
                            c = Currency(currency_id=code, num_code=0, char_code=code, name=code, value=val, nominal=1)
                        else:
                            c = Currency(currency_id=code, num_code=0, char_code=code, name=code, value=0.0, nominal=1)
                        currencies.append(c)
                except Exception as e:
                    currencies = []
                template = env.get_template("currencies.html")
                html = template.render(currencies=currencies)
                self.send_html(html)
            else:
                self.send_html("Not found", status=404)
        except Exception as e:
            self.send_html(f"Server error: {e}", status=500)


def run(server_class=HTTPServer, handler_class=SimpleHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Starting server on http://127.0.0.1:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("Stopping server")
        httpd.server_close()

if __name__ == '__main__':
    run()
