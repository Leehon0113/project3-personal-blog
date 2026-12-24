"""Two separate forms: one for creating a post, one for editing an existing post."""
from django import forms

from .models import BlogPost


class NewPostForm(forms.ModelForm):
    """Form A: create a new BlogPost. Only title and text come from the user;
    owner is always assigned from request.user in the view, never from input.
    """

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "Title", "text": "Text"}
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Give your post a title"}
            ),
            "text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 10,
                    "placeholder": "Write the full article here...",
                }
            ),
        }


class EditPostForm(forms.ModelForm):
    """Form B: update an existing BlogPost. Bound to the loaded instance so the
    original title/text are prefilled and saving updates the SAME database row.
    """

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "Title", "text": "Text"}
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "text": forms.Textarea(attrs={"class": "form-control", "rows": 10}),
        }
