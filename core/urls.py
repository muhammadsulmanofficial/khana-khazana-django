from django.urls import path
from core.views import home, menu, about, contact

urlpatterns = [
    path('', home, name='home'),
    path('menu/', menu, name='menu'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]