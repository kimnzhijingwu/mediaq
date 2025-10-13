"""
DjangoProject1 URL Configuration
"""
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("module_library/", include("module_library.urls")),
]

# 添加Swagger文档URL
if settings.DEBUG:
    from .swagger_urls import swagger_urlpatterns

    urlpatterns += swagger_urlpatterns

# Debug Toolbar URLs (只在DEBUG模式下启用)
if settings.DEBUG:
    import debug_toolbar

    urlpatterns = [
        path("__debug__/", include(debug_toolbar.urls)),
    ] + urlpatterns
