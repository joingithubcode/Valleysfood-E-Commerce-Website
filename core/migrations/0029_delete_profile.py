from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0028_remove_profile_image'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Profile',
        ),
    ]
