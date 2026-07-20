from flask import render_template, redirect, url_for, flash, abort
from flask_login import current_user, login_required

from app import db
from app.models import Post
from app.posts import posts
from app.posts.forms import PostForm


@posts.route("/post/new", methods=["GET", "POST"])
@login_required
def create_post():

    form = PostForm()

    if form.validate_on_submit():

        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )

        db.session.add(post)
        db.session.commit()

        flash(
            "Post created successfully!",
            "success"
        )

        return redirect(
            url_for("main.home")
        )

    return render_template(
        "create_post.html",
        form=form
    )


@posts.route("/post/<int:post_id>")
def post(post_id):

    post = Post.query.get_or_404(
        post_id
    )

    return render_template(
        "post.html",
        post=post
    )


@posts.route("/post/<int:post_id>/edit", methods=["GET", "POST"])
@login_required
def edit_post(post_id):

    post = Post.query.get_or_404(
        post_id
    )

    if post.author != current_user:
        abort(403)

    form = PostForm()

    if form.validate_on_submit():

        post.title = form.title.data
        post.content = form.content.data

        db.session.commit()

        flash(
            "Post updated!",
            "success"
        )

        return redirect(
            url_for(
                "posts.post",
                post_id=post.id
            )
        )

    elif request.method == "GET":
        form.title.data = post.title
        form.content.data = post.content

    return render_template(
        "edit_post.html",
        form=form
    )


@posts.route("/post/<int:post_id>/delete", methods=["POST"])
@login_required
def delete_post(post_id):

    post = Post.query.get_or_404(
        post_id
    )

    if post.author != current_user:
        abort(403)

    db.session.delete(post)
    db.session.commit()

    flash(
        "Post deleted!",
        "info"
    )

    return redirect(
        url_for("main.home")
    )
