from handlers.health_handler import HealthHandler

def get_routes():
    return [
        (r"/health", HealthHandler),
    ]
