# Generated migration for adding heartbeat tracking fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('network_sim', '0004_clientnodestatus_record_created_at_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='clientnodestatus',
            name='last_heartbeat',
            field=models.DateTimeField(blank=True, help_text='Last heartbeat received from client', null=True),
        ),
        migrations.AddField(
            model_name='clientnodestatus',
            name='heartbeat_timeout_seconds',
            field=models.IntegerField(default=30, help_text='Timeout for heartbeat detection'),
        ),
    ]
