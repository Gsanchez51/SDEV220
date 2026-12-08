"""
File: urls.py
Purpose: Defines the URL routes for the student application
connects them to the appropriate views
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_form, name='student_form'),
]