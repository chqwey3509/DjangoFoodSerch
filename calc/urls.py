from . import views
from django.urls import path

urlpatterns = [
 path('', views.home),
 path('search', views.search),
 path('add', views.add), #再多增加一個路徑
]