
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='AccountInfo',
            fields=[
                ('id', models.BigAutoField(auto_created=True,
                                           primary_key=True, serialize=False, verbose_name='ID')),
                ('tele_num', models.CharField(max_length=11)),
                ('id_num', models.CharField(max_length=18)),
                ('pass_word', models.TextField()),
                ('a_name', models.CharField(max_length=8)),
            ],
        ),
    ]
