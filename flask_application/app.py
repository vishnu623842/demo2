import os
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request


def create_app(test_config=None):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-secret-key"),
    )

    if test_config is not None:
        app.config.update(test_config)

    items = [
        {"id": 1, "title": "First item", "completed": False},
        {"id": 2, "title": "Explore Flask routes", "completed": True},
    ]

    @app.get("/")
    def index():
        return render_template("index.html", items=items)

    @app.get("/health")
    def health():
        return jsonify(
            {
                "status": "ok",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )

    @app.get("/api/items")
    def list_items():
        return jsonify({"items": items})

    @app.post("/api/items")
    def create_item():
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        if not title:
            return jsonify({"error": "Field 'title' is required."}), 400

        next_id = max((item["id"] for item in items), default=0) + 1
        new_item = {
            "id": next_id,
            "title": title,
            "completed": bool(data.get("completed", False)),
        }
        items.append(new_item)
        return jsonify(new_item), 201

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
