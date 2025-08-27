from ..models.story import StoryModel
from ..utils.slug import generate_unique_slug
from ..schemas.story_schemas import CreateStorySchema


def get_story_by_id(id: int) -> StoryModel:
    return StoryModel.get(id)


def create_story(
    title: str, content: str, user_id: int, user: "UserModel"
) -> StoryModel:
    """
    Create a new story with a unique slug.
    """
    story_schema = CreateStorySchema()
    errors = story_schema.validate(
        {"title": title, "content": content, "user_id": user_id}
    )
    if errors:
        raise ValueError(f"Validation errors: {errors}")
    slug = generate_unique_slug(title)
    story = StoryModel.create(
        title=title, slug=slug, content=content, user_id=user_id, user=user
    )
    return story


def update_story(title: str, content: str, story_id: int, user_id: int) -> StoryModel:
    """
    Update a story's title and content.
    Regenerates slug if the title changes.
    Only allowed if the user owns the story.
    """
    story_schema = CreateStorySchema()
    errors = story_schema.validate(
        {"title": title, "content": content, "user_id": user_id}
    )
    if errors:
        raise ValueError(f"Validation errors: {errors}")

    story = get_story_by_id(story_id)
    if story.user_id != user_id:
        raise PermissionError("You don't have permission to update this story.")
    if title != story.title:
        story.slug = generate_unique_slug(title)
        story.title = title
    story.content = content

    story.save()
    story.refresh()
    return story


def delete_story(story_id: int, user_id: int) -> None:
    """
    Delete a story if the user owns it.
    """
    story = get_story_by_id(story_id)
    if story.user_id != user_id:
        raise ValueError("You don't have permission to delete this story.")
    story.remove()
