import re

from django.contrib import admin
from django.urls import path, include
from django.urls import re_path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.views import serve as serve_static
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('items.urls')),
]

handler404 = 'config.views.custom_404_view'
handler500 = 'config.views.custom_500_view'

def get_media_urlpatterns():
    if settings.DEBUG:
        return static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    if not settings.SERVE_MEDIA_FILES:
        return []
    media_prefix = re.escape(settings.MEDIA_URL.lstrip('/'))
    return [
        re_path(
            rf'^{media_prefix}(?P<path>.*)$',
            serve,
            {'document_root': settings.MEDIA_ROOT},
        ),
    ]


def get_static_urlpatterns():
    if settings.DEBUG or not settings.SERVE_STATIC_FILES:
        return []
    static_prefix = re.escape(settings.STATIC_URL.lstrip('/'))
    return [
        re_path(
            rf'^{static_prefix}(?P<path>.*)$',
            serve_static,
            {'insecure': True},
        ),
    ]


urlpatterns += get_media_urlpatterns()
urlpatterns += get_static_urlpatterns()