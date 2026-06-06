from django.urls import path
from . import views

app_name = 'pizzeria'

urlpatterns = [
    path('', views.MenuItemListView.as_view(), name='menu_list'),
    path('item/<int:pk>/', views.MenuItemDetailView.as_view(), name='menu_detail'),
]
