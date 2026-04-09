import tornado.web
import json

class HealthHandler(tornado.web.RequestHandler):
    def get(self):
        self.set_header("Content-Type", "application/json")
        self.write(json.dumps({"status": "ok", "message": "Server is running"}))
