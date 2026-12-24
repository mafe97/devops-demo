"""Small Flask API used to demonstrate a container + CI/CD pipeline."""
import os
import time

from flask import Flask, jsonify

START_TIME = time.time()
VERSION = os.getenv("APP_VERSION", "dev")


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(service="devops-demo", version=VERSION)

    @app.get("/health")
    def health():
        """Liveness probe used by Docker HEALTHCHECK and the deploy step."""
        return jsonify(status="ok", uptime_seconds=round(time.time() - START_TIME, 1))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
