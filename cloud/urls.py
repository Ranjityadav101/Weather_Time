from django.urls import path
from cloud import views


urlpatterns = [
    path('',views.home,name='homepage'),
    path('contact',views.contact,name='contactpage'),
    path('about',views.about,name='aboutpage'),

]
