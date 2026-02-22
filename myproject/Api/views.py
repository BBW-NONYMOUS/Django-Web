from django.shortcuts import get_object_or_404, render
from . models import Reservation, Post, Page_list
from django.http import HttpResponse


# Create your views here.


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')


def posts_list(request):
    posts = Post.objects.all().order_by('-created_at')
    reservations = Reservation.objects.all().order_by('-date', '-time')
    pages = Page_list.objects.all().order_by('-created_at')
    return render(request, 'posts/posts_list.html', {'posts': posts, 'reservations': reservations, 'pages': pages})
    
def post_page(request, slug):
    page =  Page_list.objects.get(slug=slug)
    return render(request, 'posts/post_page.html', {'page': page})
