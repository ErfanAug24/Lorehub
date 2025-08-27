from ..models.user_model import UserModel


def get_user_by_id(id: int) -> "UserModel":
    return UserModel.get(id)

