"""
Swagger/OpenAPI documentation settings
"""

from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

# Swagger schema view configuration
schema_view = get_schema_view(
    openapi.Info(
        title="MediaQ Module Library API",
        default_version="v1",
        description="""
        MediaQ模块库管理系统API文档

        ## 功能特性
        - 模块列表查询（支持分页、过滤、搜索）
        - 模块创建、更新、删除
        - 模块详情查看
        - 高级搜索功能
        - 批量操作（删除、状态更新）

        ## 认证方式
        目前使用Django Session认证，后续可扩展为Token认证

        ## 响应格式
        所有API响应都遵循统一格式：
        ```json
        {
            "success": true/false,
            "data": {...},  // 成功时的数据
            "error": "..."  // 失败时的错误信息
        }
        ```
        """,
        terms_of_service="https://www.example.com/terms/",
        contact=openapi.Contact(email="admin@mediaq.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
    patterns=[],  # 可以指定特定的URL模式
)

# Swagger UI configuration
SWAGGER_SETTINGS = {
    "SECURITY_DEFINITIONS": {
        "Session": {"type": "apiKey", "name": "sessionid", "in": "cookie"},
        "CSRF": {"type": "apiKey", "name": "X-CSRFToken", "in": "header"},
    },
    "USE_SESSION_AUTH": True,
    "JSON_EDITOR": True,
    "SUPPORTED_SUBMIT_METHODS": ["get", "post", "put", "delete", "patch"],
    "OPERATIONS_SORTER": "alpha",
    "TAGS_SORTER": "alpha",
    "DOC_EXPANSION": "none",
    "DEEP_LINKING": True,
    "SHOW_EXTENSIONS": True,
    "DEFAULT_MODEL_RENDERING": "model",
}

# ReDoc configuration
REDOC_SETTINGS = {
    "LAZY_RENDERING": False,
    "HIDE_HOSTNAME": False,
    "EXPAND_RESPONSES": "all",
}
