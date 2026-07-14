from rest_framework import serializers

from .models import Pet, PetImagem, SolicitacaoAdocao


class PetImagemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PetImagem
        fields = (
            'id',
            'pet',
            'imagem',
            'legenda',
            'ordem',
            'capa',
            'criado_em',
        )
        read_only_fields = ('id', 'pet', 'criado_em')


class PetListSerializer(serializers.ModelSerializer):
    idade = serializers.ReadOnlyField()
    foto_capa = serializers.SerializerMethodField()

    class Meta:
        model = Pet
        fields = (
            'id',
            'nome',
            'especie',
            'porte',
            'data_nascimento',
            'idade',
            'descricao',
            'temperamento',
            'castrado',
            'vacinado',
            'vermifugado',
            'necessidades_especiais',
            'status',
            'foto_capa',
        )

    def get_foto_capa(self, obj: Pet):
        # Campo no model: capa (equivalente a principal=True no ticket)
        imagem = (
            obj.imagens.filter(capa=True).first()
            or obj.imagens.order_by('ordem', 'id').first()
        )
        if not imagem or not imagem.imagem:
            return None

        request = self.context.get('request')
        url = imagem.imagem.url
        if request is not None:
            return request.build_absolute_uri(url)
        return url


class PetDetailSerializer(PetListSerializer):
    imagens = serializers.SerializerMethodField()
    detalhes_saude = serializers.CharField(read_only=True)

    class Meta(PetListSerializer.Meta):
        fields = PetListSerializer.Meta.fields + (
            'detalhes_saude',
            'imagens',
        )

    def get_imagens(self, obj: Pet):
        request = self.context.get('request')
        imagens = obj.imagens.order_by('-capa', 'ordem', 'id')
        resultado = []
        for imagem in imagens:
            if not imagem.imagem:
                continue
            url = imagem.imagem.url
            if request is not None:
                url = request.build_absolute_uri(url)
            resultado.append(
                {
                    'id': imagem.id,
                    'url': url,
                    'legenda': imagem.legenda,
                    'capa': imagem.capa,
                    'ordem': imagem.ordem,
                }
            )
        return resultado


class SolicitacaoAdocaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolicitacaoAdocao
        fields = (
            'id',
            'pet',
            'usuario',
            'status',
            'data_solicitacao',
            'justificativa',
        )
        read_only_fields = ('id', 'usuario', 'status', 'data_solicitacao')
