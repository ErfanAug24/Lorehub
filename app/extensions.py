from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_limiter import Limiter

# from marshmallow_sqlalchemy import
from flask_marshmallow import Marshmallow
from .models import Base
from .utils.crud import CRUDMixin
from .tasks import create_celery
import redis


celery = create_celery()
db = SQLAlchemy(model_class=Base)
migrate = Migrate()
jwt = JWTManager()
bcrypt = Bcrypt()
cors = CORS()
limiter = Limiter(key_func=lambda: "global")  # Simple global rate limiting for
ma = Marshmallow()
redis_client = redis.Redis(host="localhost", port=6380, db=0, decode_responses=True)


def init_extensions(app):
    """
    Initialize all extensions with the Flask app.
    This function is called in the create_app function to set up all extensions.
    """
    celery.conf.update(app.config)
    app.celery = celery  # Attach Celery instance to app
    db.init_app(app)
    CRUDMixin.set_session(db)  # Set the session for CRUDMixin
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    cors.init_app(app)
    limiter.init_app(app)
    ma.init_app(app)
    redis_client.ping()  # Test Redis connection
    app.extensions["redis"] = redis_client  # Store Redis client in app extensions
