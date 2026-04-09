import tornado.ioloop
import tornado.web
from routes import get_routes
from dotenv import load_dotenv
import os

load_dotenv()

def make_app():
    return tornado.web.Application(get_routes())

if __name__ == "__main__":
    port = int(os.getenv("APP_PORT", 8888))
    app = make_app()
    app.listen(port)
    print(f"Server running on port {port}")
    tornado.ioloop.IOLoop.current().start()
