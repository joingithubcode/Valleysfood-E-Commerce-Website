from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0023_contactus'),
    ]

    operations = [
        migrations.DeleteModel(
            name='ContactUs',
        ),
    ]
