from typing import Any

from django.db import models
from django.db.models import Model, Prefetch
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from pets.forms import PetCreateForm, PetEditForm, PetDeleteForm
from pets.models import Pet
from photos.models import Photo



class PetAddView(CreateView):
    model = Pet
    form_class = PetCreateForm
    template_name = 'pets/pet-add-page.html'
    success_url = reverse_lazy('accounts:details', kwargs={'pk': 1})

    def get_success_url(self) -> str:
        return reverse('accounts:details', kwargs={'pk': self.request.user.pk})

    def form_valid(self, form) -> HttpResponse:
        self.object = form.save(commit=False)
        self.object.user = self.request.user
        self.object.save()
        return super().form_valid(form)

class PetDeleteView(DeleteView):
    model = Pet
    form_class = PetDeleteForm
    template_name = 'pets/pet-delete-page.html'
    slug_url_kwarg = 'pet_slug'
    success_url = reverse_lazy('accounts:details', kwargs={'pk': 1})

    def get_initial(self) -> dict[str, Any]:
        return self.object.__dict__

    def get_form_kwargs(self) -> dict[str, Any]:
        kwargs = super().get_form_kwargs()
        kwargs.update({
            'data': self.object.__dict__
        })
        return kwargs

class PetDetailView(DetailView):
    queryset = Pet.objects.prefetch_related(
            Prefetch(
                'photo_set',
                queryset= Photo.objects.prefetch_related('like_set', 'tagged_pets')
            )
        )
    template_name = 'pets/pet-details-page.html'
    slug_url_kwarg = 'pet_slug'

class PetEditView(UpdateView):
    model = Pet
    form_class = PetEditForm
    slug_url_kwarg = 'pet_slug'
    template_name = 'pets/pet-edit-page.html'

    def get_success_url(self):
        return reverse_lazy('pets:details',
                            kwargs={
                                'username': 'username',
                                'pet_slug': self.object.slug
                            }
                        )
