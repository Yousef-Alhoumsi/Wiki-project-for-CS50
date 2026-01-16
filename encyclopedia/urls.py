from django.urls import path

from . import views

app_name = "encyclopedia"

urlpatterns = [
    path("", views.index, name="index"),
    path("random/", views.randomPage, name="random"),
    path("search/", views.search, name="search"),
    path("new", views.new, name="newpage"),
    path("<str:title>/", views.entry, name="entry"),
    
]
