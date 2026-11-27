from django import forms

from common.mixins import DisabledFieldsMixin
from pets.models import Pet


class PetBaseForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'date_of_birth', 'pet_photo']
        labels = {
            'name': 'Pet name',
            'date_of_birth': 'Pet date of birth',
            'pet_photo': 'Pet photo',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter name'
            }),
            'date_of_birth': forms.DateInput(attrs={
                'type': 'date'
            }),
            'pet_photo': forms.URLInput(attrs={
                'placeholder': 'Enter pet photo url'
            }),
        }

class PetCreateForm(PetBaseForm):
    pass

class PetEditForm(PetBaseForm):
    pass

class PetDeleteForm(DisabledFieldsMixin, PetBaseForm):
    pass