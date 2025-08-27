from ..models.like import LikeModel
from .user_service import get_user_by_id
from .story_service import get_story_by_id


def like(story_id: int, user_id: int) -> LikeModel:
    user = get_user_by_id(user_id)
    story = get_story_by_id(story_id)

    # checking if it is liked once
    liked = LikeModel.filter_by(user_id=user_id, story_id=story_id).first()
    if liked:
        raise ValueError(f"You already liked Story : {story.title}")
    like_instance = LikeModel.create(
        user_id=user_id, user=user, story_id=story_id, story=story
    )
    return like_instance


def unlike(story_id: int, user_id: int) -> None:
    story = get_story_by_id(story_id)

    liked = LikeModel.filter_by(user_id=user_id, story_id=story_id).first()
    if not liked:
        raise ValueError(f"You are not liking Story : {story.title}")
    liked.remove()
