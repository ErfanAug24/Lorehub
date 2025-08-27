from sqlalchemy.orm import Session
from functools import wraps


def check_class_arguments(func):
    @wraps(func)
    def wrapper(cls, *args, **kwargs):
        valid_columns = cls.__mapper__.c.keys()
        invalid_columns = {"id"}
        for key in kwargs:
            if key not in valid_columns or key in invalid_columns:
                raise AttributeError(f"{cls.__name__} has no column '{key}'")
        return func(cls, *args, **kwargs)

    return wrapper


class CRUDMixin:
    _db: Session = None

    @classmethod
    def set_session(cls, db_session: Session):
        """
        Set the database session for the CRUD operations.
        This should be called once during application initialization.
        """
        cls._db = db_session

    @classmethod
    @check_class_arguments
    def create(cls, **kwargs):
        """
        Create a new instance of the model with the given keyword arguments.
        """
        instance = cls(**kwargs)
        cls._db.add(instance)
        cls.save()
        cls.refresh(instance)
        return instance

    @classmethod
    def get(cls, id: int):
        """
        Retrieve an instance of the model by its Primary Key.
        """
        instance = cls._db.query(cls).get(id)
        return instance

    @classmethod
    @check_class_arguments
    def filter_by(cls, **kwargs):
        """
        Retrieve pure instances of the filter_by by given field(s).
        """
        return cls._db.query(cls).filter_by(**kwargs)

    @classmethod
    def get_all(cls):
        """
        Retrieve all instances of the model."""
        instances = cls._db.query(cls).all()
        return instances

    @classmethod
    @check_class_arguments
    def update(cls, id: int, **kwargs):
        """
        Update an instance of the model with the given ID using the provided keyword arguments.
        """

        instance = cls.get(id)
        for key, value in kwargs.items():
            setattr(instance, key, value)
        instance.save()
        instance.refresh()
        return instance

    @check_class_arguments
    def update_instance(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        self.save()
        self.refresh()
        return self

    def remove(self):
        """
        Delete this specific instance from the database
        """
        self.__class__._db.delete(self)
        self.save()
        return True

    @classmethod
    def remove(cls, id: int):
        """
        Delete the instance with ID
        """
        obj = cls.get(id)
        return obj.remove()

    def save(self):
        """
        Save (update) an instance of the model.
        """
        self.__class__._db.commit()

    def refresh(self):
        self.__class__._db.refresh(self)
