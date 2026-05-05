from django.urls import path
from . import views   # same folder views.py

urlpatterns = [
    # path('', views.home),
    # path('about/', views.about),
    # path('login/',views.login)
    path('register/',views.register)
]
