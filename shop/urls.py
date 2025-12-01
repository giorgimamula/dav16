
from django.urls import path
from . import views

urlpatterns = [
    path('queries/', views.product_queries, name='product_queries'),
    path('f-expressions/', views.f_expressions_view, name='f_expressions'),
]
