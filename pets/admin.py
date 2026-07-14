from django.contrib import admin
from django.utils.html import format_html

from .models import Pet, PetImagem, SolicitacaoAdocao


class PetImagemInline(admin.TabularInline):
    model = PetImagem
    extra = 1
    fields = ('imagem', 'preview', 'legenda', 'ordem', 'capa')
    readonly_fields = ('preview',)
    ordering = ('ordem', 'id')

    @admin.display(description='Pré-visualização')
    def preview(self, obj: PetImagem):
        if obj.pk and obj.imagem:
            return format_html(
                '<img src="{}" style="max-height: 80px; max-width: 120px; '
                'object-fit: cover; border-radius: 4px;" />',
                obj.imagem.url,
            )
        return '—'


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'especie',
        'porte',
        'idade_display',
        'status',
        'castrado',
        'vacinado',
        'vermifugado',
        'necessidades_especiais',
        'atualizado_em',
    )
    list_filter = (
        'especie',
        'porte',
        'status',
        'castrado',
        'vacinado',
        'vermifugado',
        'necessidades_especiais',
    )
    search_fields = ('nome', 'descricao', 'temperamento', 'detalhes_saude')
    readonly_fields = ('idade_display', 'criado_em', 'atualizado_em')
    inlines = (PetImagemInline,)
    fieldsets = (
        (
            None,
            {
                'fields': (
                    'nome',
                    'especie',
                    'porte',
                    'data_nascimento',
                    'idade_display',
                    'status',
                )
            },
        ),
        (
            'Perfil',
            {
                'fields': ('descricao', 'temperamento'),
            },
        ),
        (
            'Saúde',
            {
                'fields': (
                    'castrado',
                    'vacinado',
                    'vermifugado',
                    'necessidades_especiais',
                    'detalhes_saude',
                )
            },
        ),
        (
            'Auditoria',
            {
                'classes': ('collapse',),
                'fields': ('criado_em', 'atualizado_em'),
            },
        ),
    )

    class Media:
        css = {
            'all': ('admin/css/custom_admin.css',),
        }

    @admin.display(description='Idade')
    def idade_display(self, obj: Pet) -> str:
        return obj.idade


@admin.register(PetImagem)
class PetImagemAdmin(admin.ModelAdmin):
    list_display = ('pet', 'preview', 'legenda', 'ordem', 'capa', 'criado_em')
    list_filter = ('capa', 'pet__especie')
    search_fields = ('pet__nome', 'legenda')
    list_editable = ('ordem', 'capa')
    autocomplete_fields = ('pet',)

    class Media:
        css = {
            'all': ('admin/css/custom_admin.css',),
        }

    @admin.display(description='Pré-visualização')
    def preview(self, obj: PetImagem):
        if obj.imagem:
            return format_html(
                '<img src="{}" style="max-height: 60px; max-width: 90px; '
                'object-fit: cover; border-radius: 4px;" />',
                obj.imagem.url,
            )
        return '—'


@admin.register(SolicitacaoAdocao)
class SolicitacaoAdocaoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'pet',
        'usuario',
        'status',
        'data_solicitacao',
    )
    list_filter = ('status', 'data_solicitacao', 'pet__especie')
    search_fields = (
        'pet__nome',
        'usuario__username',
        'usuario__email',
        'justificativa',
    )
    list_editable = ('status',)
    autocomplete_fields = ('pet', 'usuario')
    readonly_fields = ('data_solicitacao',)
    fields = (
        'pet',
        'usuario',
        'status',
        'justificativa',
        'data_solicitacao',
    )

    class Media:
        css = {
            'all': ('admin/css/custom_admin.css',),
        }
