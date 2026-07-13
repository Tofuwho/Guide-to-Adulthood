from django.urls import path
from navigator import views

app_name = 'navigator'

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('api/message/', views.chat_message, name='chat_message'),
]
