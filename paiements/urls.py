from django.urls import path
from .views import payer_candidature

urlpatterns = [
    path('payer/', payer_candidature, name='payer'),
]
