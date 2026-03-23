from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    path('', views.home, name='home'),
    path('topic/<slug:topic_slug>/', views.topic_page, name='topic'),
    path('staff/', views.staff_page, name='staff_page'),
    path('admin/', views.admin_page, name='admin_page'),
    path('api/mcq-attempt/', views.save_mcq_attempt, name='save_mcq_attempt'),
]
