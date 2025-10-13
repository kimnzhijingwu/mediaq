"""
模块库应用URL配置 - DRF风格
"""

from django.urls import include, path

from rest_framework.routers import DefaultRouter

from . import views

app_name = "module_library"

# DRF路由器配置
router = DefaultRouter()
router.register(r"modules", views.ModuleViewSet, basename="module")

urlpatterns = [
    # DRF ViewSet路由
    path("api/", include(router.urls)),
    # 自定义动作路由
    path("api/modules/search/", views.ModuleViewSet.as_view({"get": "search"}), name="module-search"),
    path("api/modules/bulk/", views.ModuleViewSet.as_view({"post": "bulk_operations"}), name="module-bulk"),
]
