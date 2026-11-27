from django.contrib.auth import get_user_model
from django.db import models

UserModel = get_user_model()

class Comment(models.Model):
    text = models.TextField(
        max_length=300,
    )
    date_and_time_of_publication = models.DateTimeField(
        auto_now_add=True,
    )
    photo = models.ForeignKey(
        to='photos.Photo',
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        to=UserModel,
        on_delete=models.CASCADE
    )

    class Meta:
        ordering = ['-date_and_time_of_publication']

class Like(models.Model):
    photo = models.ForeignKey(
        to='photos.Photo',
        on_delete=models.CASCADE,
    )

    user = models.ForeignKey(
        to=UserModel,
        on_delete=models.CASCADE
    )

