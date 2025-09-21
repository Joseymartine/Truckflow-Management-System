from django.urls import path
from . import views

app_name = 'lorries'

urlpatterns = [
    path('', views.lorry_list, name='lorry_list'),
    path('create/', views.lorry_create, name='lorry_create'),
    path('<int:pk>/', views.lorry_detail, name='lorry_detail'),
    path('<int:pk>/edit/', views.lorry_edit, name='lorry_edit'),
    path('<int:pk>/delete/', views.lorry_delete, name='lorry_delete'),
]
