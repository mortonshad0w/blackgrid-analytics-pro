# use Celery to run background tasks (async jobs, scheduled tasks, heavy processing).

from celery import Celery
import os 

# use os to set environment variables
# This tells Celery which Django settings file to use, just like how Django itself starts.
# Without this, Celery would not know your database settings, installed apps, broker config, etc.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blackgridpro.settings')

# create an instance called blackgripro to register tasks
app = Celery('blackgridpro')
app.config_from_object('django.conf:settings', namespace='CELERY') # load Celery settings from Django settings

# if an app has a file named tasks.py celery loads it
# Celery scans all installed Django apps
app.autodiscover_tasks() 