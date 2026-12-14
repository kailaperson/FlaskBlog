def post_to_tuple(post):
    return (
        post.id,
        post.title,
        post.tags,
        post.content,
        post.banner,
        post.author,
        post.views,
        post.time_stamp,
        post.last_edit_time_stamp,
        post.category,
        post.url_id,
        post.abstract,
    )