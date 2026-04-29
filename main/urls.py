from django.urls import path
from .views import home, new_detail, add_new, new_by_category

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:new_id>/', new_detail, name='new_detail'),
    path('news/<int:category_id>/', new_by_category, name='new_by_category'),
    path('news/add/', add_new, name='add_new'),
]