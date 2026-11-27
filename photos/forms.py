from django import forms

from common.mixins import DisabledFieldsMixin
from photos.models import Photo


class PhotoBaseForm(forms.ModelForm):
    class Meta:
        model = Photo
        exclude = ['user']

class PhotoCreateForm(PhotoBaseForm):
    pass

class PhotoEditForm(PhotoBaseForm):
    pass

class PhotoDeleteForm(DisabledFieldsMixin, PhotoBaseForm):
    pass