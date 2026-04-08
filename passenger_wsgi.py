import sys
import os

# Add project path
sys.path.insert(0, "/home/hightech/travel.quantumcoresoftware.com/travel")

# Activate virtualenv
activate_this = "/home/hightech/virtualenv/travel.quantumcoresoftware.com/travel/3.10/bin/activate_this.py"
exec(open(activate_this).read(), dict(__file__=activate_this))

# Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "travel.settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()