from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('db-check/', views.db_check, name='db_check'),
]
