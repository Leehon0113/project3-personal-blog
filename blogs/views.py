"""Views for the personal blog: public reading, authenticated authoring, owner checks."""
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost

# Homepage introduction text (change these two lines to personalise your own blog).
AUTHOR_NAME = "Zeng Rui (曾睿)"
AUTHOR_BIO = (
    "I am an AI student at Shenzhen University. Here I write short notes about "
    "Python programming, Django web development, and what I learn while building "
    "small projects."
)


def home(request):
    """Public homepage: meet the author and browse EVERY post without signing in.

    Posts are ordered by date_added (newest first) and each entry shows its
    title, date, and a direct link to the full text.
    """
    posts = BlogPost.objects.select_related("owner").all()
    return render(
        request,
        "blogs/home.html",
        {
            "author_name": AUTHOR_NAME,
            "author_bio": AUTHOR_BIO,
            "posts": posts,
        },
    )


def post_detail(request, pk):
    """Public full-text view: anyone can read a post without signing in."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    return render(
        request,
        "blogs/post_detail.html",
        {"post": post, "is_owner": request.user.is_authenticated and post.owner == request.user},
    )


@login_required
def new_post(request):
    """Form A: create a new post. Anonymous users are redirected to /login/.

    The owner is set from the signed-in user on save, never from form input.
    """
    if request.method == "POST":
        form = NewPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = NewPostForm()
    return render(request, "blogs/post_form.html", {"form": form, "mode": "new"})


@login_required
def edit_post(request, pk):
    """Form B: edit an existing post.

    IMPORTANT (assignment rule): check the signed-in user against post.owner
    BEFORE processing the form. A different account gets HTTP 403 and the
    database row is never modified.
    """
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    if post.owner != request.user:
        return HttpResponseForbidden(
            "403 Forbidden: you are not the owner of this post, so the edit is refused.",
            content_type="text/plain; charset=utf-8",
        )

    if request.method == "POST":
        form = EditPostForm(request.POST, instance=post)
        if form.is_valid():
            # Updates the SAME row; owner and date_added are preserved.
            form.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = EditPostForm(instance=post)
    return render(request, "blogs/post_form.html", {"form": form, "mode": "edit", "post": post})
