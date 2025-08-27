import click
from ..extensions import db
from flask import Flask


@click.command(name="create_all")
def create_all_command():
    """
    Create all database tables.
    This function is used to create all the tables defined in the models.
    """
    from ..models.revoked_token_model import RevokedTokenModel
    from ..models.user_model import UserModel
    from ..models.user_password_model import UserPasswordModel
    from ..models.account import AccountModel
    from ..models.profile import ProfileModel
    from ..models.story import StoryModel
    from ..models.comment import CommentModel
    from ..models.like import LikeModel
    from ..models.media import MediaModel
    from ..models.follow import FollowModel
    from ..models import favorite_heroes_table
    from ..models import favorite_stories_table
    from ..models.hero import HeroModel

    # from ..models import Base

    # print(Base.metadata.tables.keys())
    db.create_all()


def register_commands(app: Flask):
    """
    Register the database commands with the Flask CLI.
    """
    app.cli.add_command(create_all_command)
