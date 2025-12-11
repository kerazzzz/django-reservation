
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('company/', views.company, name='company'),
    path('viewTable/',  views.viewTables ,name="viewTable"),
    path('bookTable/',  views.bookTable ,name="bookTable"),
]
