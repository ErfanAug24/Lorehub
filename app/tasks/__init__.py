from celery import Celery
import importlib
import pkgutil


def create_celery(app=None):
    celery = Celery(
        __name__,
        broker="pyamqp://guest@localhost//",
        backend="rpc://",
        include=["app.tasks"],
    )

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery


def auto_import_tasks():
    package = __name__
    for _, module_name, _ in pkgutil.iter_modules(__path__):
        importlib.import_module(f"{package}.{module_name}")


auto_import_tasks()
