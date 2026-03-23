from django.urls import path
from . import views

app_name = 'messaging'

urlpatterns = [
    path('', views.message_list, name='list'),
    path('thread/<int:user_id>/', views.message_thread, name='thread'),
    path('send/', views.send_message, name='send'),
]
