
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('hoteltest', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Employ',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('e_id', models.CharField(max_length=4)),
                ('e_duty', models.CharField(max_length=8)),
                ('e_salary', models.FloatField()),
                ('e_root', models.CharField(max_length=8)),
            ],
        ),
        migrations.CreateModel(
            name='Entertain',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('e_id', models.CharField(max_length=4)),
                ('e_name', models.CharField(max_length=8)),
                ('e_place', models.CharField(max_length=20)),
                ('e_price', models.FloatField()),
                ('e_time', models.CharField(max_length=20)),
            ],
        ),
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('p_id', models.CharField(max_length=4)),
                ('p_name', models.CharField(max_length=20)),
                ('p_price', models.FloatField()),
                ('p_num', models.IntegerField()),
            ],
        ),
        migrations.CreateModel(
            name='RoomInfo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('r_id', models.CharField(max_length=4)),
                ('r_type', models.CharField(max_length=8)),
                ('r_price', models.FloatField()),
                ('r_in', models.CharField(max_length=1)),
                ('r_clean', models.CharField(max_length=1)),
            ],
        ),
    ]
