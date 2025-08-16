from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0021_usertracking'),
    ]

    operations = [
        migrations.DeleteModel(
            name='UserTracking',
        ),
    ]
