from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0027_profile_user'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='profile',
            name='image',
        ),
    ]
