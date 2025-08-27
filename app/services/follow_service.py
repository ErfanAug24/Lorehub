from ..models.follow import FollowModel
from .user_service import get_user_by_id


def follow(user_id: int, target_id: int) -> FollowModel:
    """
    Follow another user by creating a FollowModel entry.
    Raises if already followed.
    """
    if user_id == target_id:
        raise ValueError("You cannot follow yourself.")
    follower = get_user_by_id(user_id)
    followed = get_user_by_id(target_id)
    existing = FollowModel.filter_by(follower_id=user_id, followed_id=target_id).first()
    if existing:
        raise ValueError(f"You already followed {followed.fullname}")
    follow_instance = FollowModel.create(
        follower_id=follower.id,
        follower=follower,
        followed_id=followed.id,
        followed=followed,
    )
    return follow_instance


def unfollow(user_id: int, target_id: int) -> None:
    """
    Unfollow another user.

    Raises:
        ValueError: if trying to unfollow oneself or not already following the user.
    """
    if user_id == target_id:
        raise ValueError("You cannot unfollow yourself.")
    followed = get_user_by_id(target_id)
    existing = FollowModel.filter_by(follower_id=user_id, followed_id=target_id).first()
    if not existing:
        raise ValueError(f"You are not following {followed.fullname}")
    existing.remove()
