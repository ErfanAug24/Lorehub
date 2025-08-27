from ..models.account import AccountModel


def get_account(user_id: int):
    return AccountModel.filter_by(user_id=user_id).first()


def create_account(user_id: int, user: "UserModel"):
    return AccountModel.create(user_id=user_id, user=user)


def update_account(user_id: int, **kwargs):
    account = AccountModel.filter_by(user_id=user_id).first()
    return account.update_instance(**kwargs)


def delete_account(user_id: int):
    account = AccountModel.filter_by(user_id=user_id).first()
    account.remove()
