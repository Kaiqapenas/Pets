from django.shortcuts import get_object_or_404, render
from rest_framework import generics, status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Pet, PetImagem
from .serializers import (
    PetDetailSerializer,
    PetImagemSerializer,
    PetListSerializer,
    SolicitacaoAdocaoSerializer,
)


def galeria_view(request):
    return render(request, 'pets/galeria.html')


class PetListView(generics.ListAPIView):
    """Catálogo público de pets com filtros por espécie, porte e status."""

    serializer_class = PetListSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Pet.objects.prefetch_related('imagens').all()
        params = self.request.query_params

        especie = params.get('especie')
        if especie:
            queryset = queryset.filter(especie=especie)

        porte = params.get('porte')
        if porte:
            queryset = queryset.filter(porte=porte)

        status_filtro = params.get('status', Pet.Status.DISPONIVEL)
        queryset = queryset.filter(status=status_filtro)

        return queryset


class PetDetailView(generics.RetrieveAPIView):
    """Detalhe público do pet com galeria completa de imagens."""

    serializer_class = PetDetailSerializer
    permission_classes = [AllowAny]
    queryset = Pet.objects.prefetch_related('imagens').all()
    lookup_url_kwarg = 'pet_id'


class PetGaleriaUploadView(APIView):
    """Upload de imagens da galeria — restrito a usuários staff/admin."""

    parser_classes = (MultiPartParser, FormParser)
    permission_classes = [IsAdminUser]

    def post(self, request, pet_id):
        pet = get_object_or_404(Pet, pk=pet_id)
        arquivos = request.FILES.getlist('imagens')

        if not arquivos:
            return Response(
                {'detail': 'Nenhuma imagem enviada. Use o campo "imagens".'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        imagens_criadas = []
        ordem_base = pet.imagens.count()

        for indice, arquivo in enumerate(arquivos):
            imagem = PetImagem(
                pet=pet,
                imagem=arquivo,
                ordem=ordem_base + indice,
            )
            imagem.save()
            imagens_criadas.append(imagem)

        serializer = PetImagemSerializer(
            imagens_criadas,
            many=True,
            context={'request': request},
        )
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SolicitacaoAdocaoCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SolicitacaoAdocaoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        solicitacao = serializer.save(usuario=request.user)
        return Response(
            SolicitacaoAdocaoSerializer(solicitacao).data,
            status=status.HTTP_201_CREATED,
        )
