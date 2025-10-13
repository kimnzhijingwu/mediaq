"""
Swagger API 文档 URL 配置
"""

from django.urls import path, re_path

from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

# API 信息配置
schema_view = get_schema_view(
    openapi.Info(
        title="MediaQ API 文档",
        default_version="v1",
        description="""
        MediaQ 项目 API 文档

        ## 功能模块
        - **模块管理**: 模块的增删改查操作
        - **模块搜索**: 高级搜索功能
        - **批量操作**: 批量删除和状态更新

        ## 使用说明
        1. 所有 API 均支持 JSON 格式
        2. 返回数据统一格式：`{"success": true/false, "data": {...}, "error": "..."}`
        3. 分页参数：`page` (页码), `page_size` (每页数量)

        ## 测试说明
        - 当前为开发环境，已禁用 CSRF 保护以便测试
        - 所有接口均允许匿名访问
        """,
        terms_of_service="https://www.example.com/policies/terms/",
        contact=openapi.Contact(email="contact@example.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
    authentication_classes=[],  # 禁用认证以简化测试
)

# Swagger URL 模式
swagger_urlpatterns = [
    # Swagger UI
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    # ReDoc UI
    path(
        "redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
    # JSON Schema
    re_path(
        r"^swagger(?P<format>\.json|\.yaml)$",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
]
