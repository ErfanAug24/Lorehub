from ..models.story import StoryModel
from slugify import slugify


def generate_unique_slug(
    title: str,
) -> str:
    """
    Generates a unique slug for a story based on its title.
    If a conflict exists, appends -1, -2, etc. until it's unique.
    """
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while StoryModel.filter_by(slug=slug).first():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug


