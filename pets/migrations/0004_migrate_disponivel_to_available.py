from django.db import migrations


def forwards(apps, schema_editor):
    Pet = apps.get_model('pets', 'Pet')
    Pet.objects.filter(status='DISPONIVEL').update(status='available')


def backwards(apps, schema_editor):
    Pet = apps.get_model('pets', 'Pet')
    Pet.objects.filter(status='available').update(status='DISPONIVEL')


class Migration(migrations.Migration):

    dependencies = [
        ('pets', '0003_alter_pet_status_available'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
