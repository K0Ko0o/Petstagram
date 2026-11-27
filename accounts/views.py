from typing import Any

from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Count, Sum
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DetailView
from django.views.generic.edit import UpdateView, DeleteView

from accounts.forms import AppUserCreateForm, ProfileEditForm
from accounts.models import Profile
from common.mixins import CheckIsOwnerMixin

UserModel = get_user_model()

class RegisterAppUserView(CreateView):
    model = UserModel
    form_class = AppUserCreateForm
    template_name = 'accounts/register-page.html'
    success_url = reverse_lazy('accounts:login')

class LoginAppUserView(LoginView):
    template_name = 'accounts/login-page.html'

class LogoutAppUserView(LogoutView):
    pass

class ProfileUpdateView(CheckIsOwnerMixin, LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileEditForm
    template_name = 'accounts/profile-edit-page.html'

    def get_success_url(self) -> str:
        return reverse('accounts:details', kwargs={'pk': self.object.pk})

class ProfileDetailView(CheckIsOwnerMixin, LoginRequiredMixin, DetailView):
    model = Profile
    template_name = 'accounts/profile-details-page.html'

    def get_context_data(self, **kwargs: Any):
        context = super().get_context_data(**kwargs)
        context['total_likes'] = self.object.user.photo_set.annotate(
            num_likes=Count('like'),
        ).aggregate(total_likes=Sum('num_likes')).get('total_likes', 0)
        context['total_pets'] = self.object.user.pets.count()
        context['total_photos'] = self.object.user.photo_set.count()

        return context


class UserDeleteView(DeleteView):
    model = UserModel
    template_name = 'accounts/profile-delete-page.html'
    success_url = reverse_lazy('common:homepage')

    def get_object(self, query_set=None):
        return self.request.user

    def delete(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        user = self.get_object()
        user.delete()
        return redirect(self.get_success_url())

def profile_details_view(request: HttpRequest, pk: int) -> HttpResponse:
    return render(request, 'accounts/profile-details-page.html')
