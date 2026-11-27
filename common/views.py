from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Model, QuerySet, Exists
from django.db.models.expressions import OuterRef
from django.http.response import HttpResponse
from django.http.request import HttpRequest
from django.shortcuts import render, get_object_or_404, redirect, resolve_url
from django.views.generic.list import ListView
from pyperclip import copy

from common.forms import SearchForm, CommentCreateForm
from common.models import Like
from photos.models import Photo

class HomeView(ListView):
    context_object_name = 'all_photos'
    paginate_by = 1
    template_name = 'common/home-page.html'

    def get_queryset(self) -> QuerySet:
        qs =  Photo.objects.prefetch_related('tagged_pets', 'like_set').order_by('-date_of_publication')
        pet_name = self.request.GET.get('pet_name')

        if pet_name:
            qs = qs.filter(tagged_pets__name__icontains=pet_name)

        if self.request.user.is_authenticated:
            qs = qs.annotate(
                is_liked_by_user=Exists(
                    Like.objects.filter(
                        photo_id=OuterRef('pk'),
                        user=self.request.user
                    )
                )
            )

        else:
            qs = qs.annotate(
                is_liked_by_user=Exists(Like.objects.none())
                )

        return qs

@login_required
def like_functionality_view(request: HttpRequest, photo_id: int) -> HttpResponse:
    photo = get_object_or_404(Photo, id=photo_id)
    liked_object = Like.objects.filter(photo_id=photo.id, user=request.user).first()

    if liked_object:
        liked_object.delete()

    else:
        like = Like(photo=photo, user=request.user)
        like.save()

    return redirect(request.META['HTTP_REFERER'] + f'#{photo_id}')

def share_functionality_view(request: HttpRequest, photo_id: int) -> HttpResponse:
    copy(request.META['HTTP_HOST'] + resolve_url('photos:details', photo_id))

    return redirect(request.META['HTTP_REFERER'] + f'#{photo_id}')

@login_required
def add_comment_view(request: HttpRequest, photo_id: int) -> HttpResponse:
    if request.method == 'POST':
        photo = get_object_or_404(Photo, id=photo_id)
        form = CommentCreateForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.photo = photo
            comment.user = request.user
            comment.save()

        return redirect(request.META['HTTP_REFERER'] + f'#{photo_id}')
