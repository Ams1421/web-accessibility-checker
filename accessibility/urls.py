# accessibility/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('history/', views.history, name='history'),  # ✅ added history URL
    path('download/excel/', views.download_excel, name='download_excel'),
    path('download/pdf/', views.download_pdf, name='download_pdf'),
]