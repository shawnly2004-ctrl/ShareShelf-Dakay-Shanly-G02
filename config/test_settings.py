import os

os.environ['DEBUG'] = 'True'
os.environ['PYTHON_DOTENV_DISABLED'] = '1'
for setting in ('DB_NAME', 'DB_USER', 'DB_PASSWORD', 'DB_HOST', 'DB_PORT'):
    os.environ.pop(setting, None)

from .settings import *


SECRET_KEY = 'test-only-shareshelf-secret'
DEBUG = True
ALLOWED_HOSTS = ['testserver', 'localhost', '127.0.0.1']
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    },
}
