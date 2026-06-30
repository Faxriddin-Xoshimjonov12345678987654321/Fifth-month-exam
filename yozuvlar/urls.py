from django.urls import path

from . import views



urlpatterns = [
    path('authors/', views.author_page),
    path('records/', views.record_page),

]