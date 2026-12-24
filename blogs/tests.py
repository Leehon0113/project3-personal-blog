"""Automated acceptance tests matching the four access scenarios in the assignment PPT."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost

User = get_user_model()


class BlogAccessRuleTests(TestCase):
    """Demonstrate guest / author / other-account behaviour end to end."""

    def setUp(self):
        self.mina = User.objects.create_user(username="Mina", password="mina123456")
        self.kai = User.objects.create_user(username="Kai", password="kai123456")
        self.post = BlogPost.objects.create(
            title="Original Title", text="Original full text.", owner=self.mina
        )

    def test_01_guest_can_read_homepage_and_full_post(self):
        """Guest: all posts are public, dated, with a link to the full text."""
        home = self.client.get(reverse("home"))
        self.assertEqual(home.status_code, 200)
        self.assertContains(home, "Zeng Rui")
        self.assertContains(home, self.post.title)
        self.assertContains(home, self.post.date_added.strftime("%Y-%m-%d"))
        detail = self.client.get(reverse("post_detail", args=[self.post.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Original full text.")
        self.assertNotContains(detail, "Edit this post")

    def test_02_guest_must_sign_in_to_add_or_edit(self):
        """Guest: attempting to add or edit is redirected to the login page."""
        add_url = reverse("new_post")
        edit_url = reverse("edit_post", args=[self.post.pk])
        for url in (add_url, edit_url):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response.url)
        post_response = self.client.post(
            add_url, {"title": "Unauthorized", "text": "Should not be saved"}
        )
        self.assertEqual(post_response.status_code, 302)
        self.assertFalse(BlogPost.objects.filter(title="Unauthorized").exists())

    def test_03_mina_can_publish_and_edit_her_own_post(self):
        """Mina: publish a new post, then edit its title; the same post is updated."""
        self.client.login(username="Mina", password="mina123456")
        created = self.client.post(
            reverse("new_post"),
            {"title": "Mina's New Post", "text": "Published by Mina."},
        )
        self.assertEqual(created.status_code, 302)
        new_post = BlogPost.objects.get(title="Mina's New Post")
        self.assertEqual(new_post.owner, self.mina)

        edited = self.client.post(
            reverse("edit_post", args=[new_post.pk]),
            {"title": "Mina's Renamed Post", "text": "Published by Mina."},
        )
        self.assertEqual(edited.status_code, 302)
        self.assertEqual(edited.url, reverse("post_detail", args=[new_post.pk]))
        new_post.refresh_from_db()
        self.assertEqual(new_post.title, "Mina's Renamed Post")
        self.assertEqual(new_post.owner, self.mina)  # owner survives reload
        self.assertEqual(new_post.text, "Published by Mina.")
        self.assertEqual(BlogPost.objects.filter(pk=new_post.pk).count(), 1)

        # Editing the original post's title also works for its owner
        self.client.post(
            reverse("edit_post", args=[self.post.pk]),
            {"title": "Updated Title", "text": "Original full text."},
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated Title")
        self.assertEqual(self.post.owner, self.mina)

    def test_04_kai_cannot_edit_minas_post(self):
        """Kai: editing Mina's post is refused (403) and the row is unchanged."""
        self.client.login(username="Kai", password="kai123456")
        get_response = self.client.get(reverse("edit_post", args=[self.post.pk]))
        self.assertEqual(get_response.status_code, 403)
        post_response = self.client.post(
            reverse("edit_post", args=[self.post.pk]),
            {"title": "Hacked Title", "text": "Hacked text"},
        )
        self.assertEqual(post_response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original Title")
        self.assertEqual(self.post.text, "Original full text.")
        self.assertEqual(self.post.owner, self.mina)
