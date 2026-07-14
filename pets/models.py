import sys
from datetime import date
from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.db import models
from django.utils.translation import gettext_lazy as _
from PIL import Image


class Pet(models.Model):
    class Especie(models.TextChoices):
        CAO = 'CAO', _('Cão')
        GATO = 'GATO', _('Gato')
        OUTRO = 'OUTRO', _('Outro')

    class Porte(models.TextChoices):
        PEQUENO = 'P', _('Pequeno')
        MEDIO = 'M', _('Médio')
        GRANDE = 'G', _('Grande')

    class Status(models.TextChoices):
        DISPONIVEL = 'available', _('Disponível')
        EM_TRIAGEM = 'EM_TRIAGEM', _('Em triagem')
        RESERVADO = 'RESERVADO', _('Reservado')
        ADOTADO = 'adopted', _('Adotado')

    nome = models.CharField(_('nome'), max_length=120)
    especie = models.CharField(
        _('espécie'),
        max_length=10,
        choices=Especie.choices,
    )
    porte = models.CharField(
        _('porte'),
        max_length=1,
        choices=Porte.choices,
    )
    data_nascimento = models.DateField(_('data de nascimento'))
    descricao = models.TextField(_('descrição'), blank=True)
    temperamento = models.CharField(_('temperamento'), max_length=255, blank=True)

    # Indicadores de saúde
    castrado = models.BooleanField(_('castrado'), default=False)
    vacinado = models.BooleanField(_('vacinado'), default=False)
    vermifugado = models.BooleanField(_('vermifugado'), default=False)
    necessidades_especiais = models.BooleanField(
        _('necessidades especiais'),
        default=False,
    )
    detalhes_saude = models.TextField(_('detalhes de saúde'), blank=True)

    status = models.CharField(
        _('status'),
        max_length=20,
        choices=Status.choices,
        default=Status.DISPONIVEL,
    )
    criado_em = models.DateTimeField(_('criado em'), auto_now_add=True)
    atualizado_em = models.DateTimeField(_('atualizado em'), auto_now=True)

    class Meta:
        verbose_name = _('pet')
        verbose_name_plural = _('pets')
        ordering = ['nome']

    def __str__(self) -> str:
        return f'{self.nome} ({self.get_especie_display()})'

    @property
    def idade(self) -> str:
        """Calcula a idade atual em anos e/ou meses a partir da data de nascimento."""
        if not self.data_nascimento:
            return 'Idade desconhecida'

        hoje = date.today()
        if self.data_nascimento > hoje:
            return 'Data de nascimento inválida'

        anos = hoje.year - self.data_nascimento.year
        meses = hoje.month - self.data_nascimento.month

        if hoje.day < self.data_nascimento.day:
            meses -= 1

        if meses < 0:
            anos -= 1
            meses += 12

        if anos == 0 and meses == 0:
            return 'Menos de 1 mês'
        if anos == 0:
            return f'{meses} mês' if meses == 1 else f'{meses} meses'
        if meses == 0:
            return f'{anos} ano' if anos == 1 else f'{anos} anos'

        parte_anos = f'{anos} ano' if anos == 1 else f'{anos} anos'
        parte_meses = f'{meses} mês' if meses == 1 else f'{meses} meses'
        return f'{parte_anos} e {parte_meses}'


class PetImagem(models.Model):
    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='imagens',
        verbose_name=_('pet'),
    )
    imagem = models.ImageField(_('imagem'), upload_to='pets/%Y/%m/')
    legenda = models.CharField(_('legenda'), max_length=200, blank=True)
    ordem = models.PositiveIntegerField(_('ordem'), default=0)
    capa = models.BooleanField(_('imagem de capa'), default=False)
    criado_em = models.DateTimeField(_('criado em'), auto_now_add=True)

    class Meta:
        verbose_name = _('imagem do pet')
        verbose_name_plural = _('imagens do pet')
        ordering = ['ordem', 'id']

    def __str__(self) -> str:
        tipo = _('capa') if self.capa else _('galeria')
        return f'{self.pet.nome} — {tipo}'

    def save(self, *args, **kwargs):
        if self.imagem and hasattr(self.imagem, 'file'):
            processar = True
            if self.pk:
                try:
                    anterior = PetImagem.objects.get(pk=self.pk)
                    processar = anterior.imagem != self.imagem
                except PetImagem.DoesNotExist:
                    processar = True

            if processar:
                self.imagem = self._otimizar_imagem(self.imagem)

        super().save(*args, **kwargs)

    def _otimizar_imagem(self, arquivo) -> InMemoryUploadedFile:
        img = Image.open(arquivo)

        if img.mode in ('RGBA', 'LA', 'P'):
            fundo = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            alpha = img.split()[-1] if img.mode in ('RGBA', 'LA') else None
            if alpha is not None:
                fundo.paste(img, mask=alpha)
            else:
                fundo.paste(img)
            img = fundo
        elif img.mode != 'RGB':
            img = img.convert('RGB')

        img.thumbnail((1200, 1200), Image.Resampling.LANCZOS)

        buffer = BytesIO()
        img.save(buffer, format='WEBP', quality=80, optimize=True)
        buffer.seek(0)

        nome_base = Path(arquivo.name).stem
        nome_webp = f'{nome_base}.webp'

        return InMemoryUploadedFile(
            buffer,
            'ImageField',
            nome_webp,
            'image/webp',
            sys.getsizeof(buffer),
            None,
        )


class SolicitacaoAdocao(models.Model):
    class Status(models.TextChoices):
        PENDENTE = 'Pendente', _('Pendente')
        APROVADA = 'Aprovada', _('Aprovada')
        RECUSADA = 'Recusada', _('Recusada')

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='solicitacoes',
        verbose_name=_('pet'),
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='solicitacoes_adocao',
        verbose_name=_('usuário'),
    )
    status = models.CharField(
        _('status'),
        max_length=20,
        choices=Status.choices,
        default=Status.PENDENTE,
    )
    data_solicitacao = models.DateTimeField(
        _('data da solicitação'),
        auto_now_add=True,
    )
    justificativa = models.TextField(_('justificativa'))

    class Meta:
        verbose_name = _('solicitação de adoção')
        verbose_name_plural = _('solicitações de adoção')
        ordering = ['-data_solicitacao']

    def __str__(self) -> str:
        return f'{self.usuario} → {self.pet.nome} ({self.status})'

    def save(self, *args, **kwargs):
        status_anterior = None
        if self.pk:
            status_anterior = (
                SolicitacaoAdocao.objects.filter(pk=self.pk)
                .values_list('status', flat=True)
                .first()
            )

        super().save(*args, **kwargs)

        if (
            self.status == self.Status.APROVADA
            and status_anterior != self.Status.APROVADA
        ):
            if self.pet.status != Pet.Status.ADOTADO:
                self.pet.status = Pet.Status.ADOTADO  # 'adopted'
                self.pet.save(update_fields=['status', 'atualizado_em'])
