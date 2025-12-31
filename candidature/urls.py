from django.urls import path
from .views import deposer_candidature, dashboard_admin, changer_statut, statut_candidature

urlpatterns = [
    path('deposer/', deposer_candidature, name='deposer_candidature'),
    path('statut/', statut_candidature, name='statut_candidature'),
    path('admin/dashboard/', dashboard_admin, name='dashboard_admin'),
    path('admin/statut/<int:id>/<str:statut>/', changer_statut, name='changer_statut'),
    

]

