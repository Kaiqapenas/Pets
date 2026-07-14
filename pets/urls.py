from django.urls import path

from .views import (
    PetDetailView,
    PetGaleriaUploadView,
    PetListView,
    SolicitacaoAdocaoCreateView,
)

urlpatterns = [
    path('pets/', PetListView.as_view(), name='pet-list'),
    path('pets/<int:pet_id>/', PetDetailView.as_view(), name='pet-detail'),
    path(
        'pets/<int:pet_id>/galeria/',
        PetGaleriaUploadView.as_view(),
        name='pet-galeria-upload',
    ),
    path(
        'adocoes/',
        SolicitacaoAdocaoCreateView.as_view(),
        name='solicitacao-adocao-create',
    ),
]
