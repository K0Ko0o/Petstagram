from cloudinary.models import CloudinaryField
from django.contrib.auth import get_user, get_user_model
from django.core.validators import MinLengthValidator
from django.db import models

from photos.validator import SizeValidator

UserModel = get_user_model()

class Photo(models.Model):
    photo_url = CloudinaryField(
        'image'
    )
    description = models.CharField(
        max_length=300,
        validators=[
            MinLengthValidator(10)
        ],
        blank=True,
        null=True,
    )
    location = models.CharField(
        max_length=30,
    )
    tagged_pets = models.ManyToManyField(
        to='pets.Pet',
        blank=True,
    )
    date_of_publication = models.DateField(
        auto_now=True
    )
    user = models.ForeignKey(
        to=UserModel,
        on_delete=models.CASCADE
    )