from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0030_vendor_email'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='vendor',
            name='cover_image',
        ),
    ]
