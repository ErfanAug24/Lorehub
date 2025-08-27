from flask import Flask
import os
import sys
from typing import Dict
from .utils.database_clies import register_commands


def create_app(
    test_config_mapping: Dict = None, app_config: str = "config.DevelopmentConfig"
) -> Flask:
    app = Flask(__name__, instance_relative_config=True)

    os.makedirs(app.instance_path, exist_ok=True)
    append_instance_path(app)
    if test_config_mapping is None:
        app.config.from_object(app_config)
    else:
        app.config.from_mapping(test_config_mapping)

    from .extensions import init_extensions

    init_extensions(app)
    register_commands(app)
    app.route("/")(lambda: "Hello, World!")

    return app


def append_instance_path(app):
    if not sys.path.__contains__(app.instance_path):
        sys.path.append(app.instance_path)
