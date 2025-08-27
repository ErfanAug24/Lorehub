from ..extensions import bcrypt, redis_client
from ..models.user_model import UserModel
from ..models.user_password_model import UserPasswordModel
from ..models.revoked_token_model import RevokedTokenModel
from ..tasks.email_tasks import send_email
import uuid
from ..schemas.user_schemas import UserRegisterationSchema, UserLoginSchema


def register_user(
    username: str, email: str, password: str, fullname: str = None
) -> UserModel:
    """
    Register a new user with hashed password and send a welcome email.
    """
    # Validate input data
    user_schema = UserRegisterationSchema()
    errors = user_schema.validate(
        {
            "username": username,
            "email": email,
            "password": password,
            "fullname": fullname,
        }
    )
    if errors:
        raise ValueError(f"Validation errors: {errors}")
    # Check if user already exists
    if UserModel.filter_by(username=username).first():
        raise ValueError("Username already exists.")
    if UserModel.filter_by(email=email).first():
        raise ValueError("Email already exists.")
    # Hash the password and create user
    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
    new_user = UserModel.create(
        username=username, email=email, password=hashed_password, fullname=fullname
    )
    UserPasswordModel.create(
        user_id=new_user.id, user=new_user, password_hash=hashed_password
    )
    send_email(
        to_email=email,
        body="Welcome to Lorehub!",
        from_email="ershirkhanei261384@gmail.com",
    )
    return new_user


def login_user(email: str, password: str) -> UserModel:
    """
    Authenticate a user by email and password.
    Returns the user object if authentication is successful, otherwise None.
    """
    # Validate input data
    user_schema = UserLoginSchema()
    errors = user_schema.validate({"email": email, "password": password})
    if errors:
        raise ValueError(f"Validation errors: {errors}")
    # Check if user exists and password matches
    user = UserModel.filter_by(email=email).first()
    if user and bcrypt.check_password_hash(user.password, password):
        return user
    return None


def logout_user(jti: str, user_id: int) -> None:
    """Revoke the user's access token by storing its JTI in the database."""

    revoked_token = RevokedTokenModel.create(
        jti=jti,
        ttype="access",
        reason="User logged out",
        user_id=user_id,
        user=UserModel.get(user_id),
    )
    return revoked_token


def validate_rest_token(username: str, token: str) -> bool:
    """
    Validate the password reset token for a user.
    """
    redis_key = f"password_reset_{username}"
    stored_token = redis_client.get(redis_key)
    if stored_token and stored_token.decode("utf-8") == token:
        return True
    return False


def initiate_password_reset(email: str) -> None:
    """
    Initiate the password reset process by generating a token and sending it to the user's email.
    """

    user = UserModel.filter_by(email=email).first()
    if user:
        reset_token = str(uuid.uuid4().hex)
        redis_client.setex(f"password_reset_{user.username}", 900, reset_token)
        send_email(
            subject="Lorehub Password Reset",
            body=f"Your password reset token is: {reset_token}",
            to_email=user.email,
            from_email="ershirkhanei261384@gmail.com",
        )


def reset_password(username: str, token: str, new_password: str) -> None:
    """Reset the user's password using the provided token."""
    user = UserModel.filter_by(username=username).first()
    if not user:
        raise ValueError("User not found.")
    if validate_rest_token(username, token):
        if bcrypt.check_password_hash(get_user_last_password(user.id), new_password):
            raise ValueError("New password cannot be the same as the last password.")
        redis_client.delete(f"password_reset_{username}")
        new_password_hash = bcrypt.generate_password_hash(new_password).decode("utf-8")
        UserPasswordModel.create(
            user_id=user.id,
            user=user,
            password_hash=new_password_hash,
        )


def get_user_last_password(username: str) -> str:
    """
    Retrieve the last password of a user.
    """
    return (
        UserPasswordModel.filter_by(username=username)
        .order_by(UserPasswordModel.created_at.desc())
        .first()
        .hashed_password
    )


def change_password(username: str, current_password: str, new_password: str) -> None:
    """
    Change the user's password if the current password is correct.
    """
    user_schema = UserLoginSchema()
    errors = None
    for i in [current_password, new_password]:
        errors = user_schema.load({"password": i})
    if errors:
        raise ValueError(f"Validation errors : {errors}")

    user = UserModel.filter_by(username=username).first()
    if not user:
        raise ValueError("User not found.")

    if not bcrypt.check_password_hash(
        get_user_last_password(username), current_password
    ):
        raise ValueError("Current password is incorrect.")

    if bcrypt.check_password_hash(get_user_last_password(username), new_password):
        raise ValueError("New password cannot be the same as the last password.")

    new_password_hash = bcrypt.generate_password_hash(new_password).decode("utf-8")
    UserPasswordModel.create(
        user_id=user.id,
        user=user,
        password_hash=new_password_hash,
    )
