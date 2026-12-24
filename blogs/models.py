"""Data model for a single blog article (BlogPost)."""
from django.conf import settings
from django.db import models
from django.urls import reverse


class BlogPost(models.Model):
    """One article in the personal blog.

    Fields required by the assignment:
    - title: article heading
    - text: full article body
    - date_added: creation timestamp (auto-filled)
    - owner: the signed-in user who wrote the post (protected on delete)
    """

    title = models.CharField(max_length=200, help_text="Article heading")
    text = models.TextField(help_text="Full article body")
    date_added = models.DateTimeField(
        auto_now_add=True, help_text="When this post was created"
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,  # Keep the post and its owner after reload
        related_name="blog_posts",
        help_text="The user who wrote this post",
    )

    class Meta:
        # Newest first on the homepage so dated posts are easy to scan.
        ordering = ["-date_added"]

    def __str__(self):
        return f"{self.title} ({self.owner.username})"

    def get_absolute_url(self):
        """Canonical detail URL for this post."""
        return reverse("post_detail", args=[self.pk])
