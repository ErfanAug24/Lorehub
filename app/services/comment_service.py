from ..models.comment import CommentModel


def get_comment(id: int) -> CommentModel:
    return CommentModel.get(id)


def put_comment(
    content: str,
    user_id: int,
    user: "UserModel",
    *,
    story_id: int = None,
    story: "StoryModel" = None,
    parent_id: int = None,
    parent: "CommentModel" = None,
) -> "CommentModel":
    """
    Create a comment or a reply.

    - If story_id and story are provided → create a top-level comment
    - If parent_id and parent are provided → create a reply (under the same story)
    - Returns the created CommentModel
    """
    # if this is a simple comment under a story
    if story_id and story and not parent_id:
        CommentModel.create(
            content=content, user_id=user_id, user=user, story_id=story_id, story=story
        )
    # if this is a reply
    elif parent_id and parent:
        CommentModel.create(
            content=content,
            user_id=user_id,
            user=user,
            story_id=parent.story_id,
            story=parent.story,
            parent_id=parent_id,
            parent=parent,
        )
    else:
        raise ValueError("Invalid comment input: must provide either story or parent.")


def edit_comment(
    content: str,
    user_id: int,
    comment_id: int = None,
) -> "CommentModel":
    """
    Edit a comment (or reply) by ID if owned by the user.
    """
    comment = get_comment(comment_id)
    if not comment:
        raise ValueError("Comment not found.")
    if comment.user_id != user_id:
        raise PermissionError("You cannot edit this comment.")

    comment.content = content
    comment.save()
    comment.refresh()
    return comment


def delete_comment(comment_id: int, user_id: int) -> None:
    """
    Delete a comment (or reply) by ID if owned by the user.
    """
    comment = get_comment(comment_id)
    if not comment:
        raise ValueError("Comment not found.")
    if comment.user_id != user_id:
        raise PermissionError("You cannot delete this comment.")

    comment.remove()
