import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'readychat_backend_poc.settings')
application = get_wsgi_application()
