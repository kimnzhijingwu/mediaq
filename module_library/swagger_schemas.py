"""
模块库API的Swagger文档定义
"""

from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from .serializers import (
    BulkOperationResponseSerializer,
    BulkOperationSerializer,
    ErrorResponseSerializer,
    ModuleCreateSerializer,
    ModuleDetailResponseSerializer,
    ModuleListResponseSerializer,
    ModuleUpdateSerializer,
    SearchResponseSerializer,
)

# 通用参数定义
page_param = openapi.Parameter("page", openapi.IN_QUERY, description="页码", type=openapi.TYPE_INTEGER, default=1)
page_size_param = openapi.Parameter(
    "page_size",
    openapi.IN_QUERY,
    description="每页数量",
    type=openapi.TYPE_INTEGER,
    default=10,
)
category_param = openapi.Parameter("category", openapi.IN_QUERY, description="模块分类", type=openapi.TYPE_STRING)
type_param = openapi.Parameter("type", openapi.IN_QUERY, description="模块类型", type=openapi.TYPE_STRING)
status_param = openapi.Parameter("status", openapi.IN_QUERY, description="模块状态", type=openapi.TYPE_STRING)
search_param = openapi.Parameter(
    "search",
    openapi.IN_QUERY,
    description="搜索关键词（模块名或分类）",
    type=openapi.TYPE_STRING,
)
query_param = openapi.Parameter(
    "q",
    openapi.IN_QUERY,
    description="搜索关键词",
    type=openapi.TYPE_STRING,
    required=True,
)

# 响应定义
responses_200_list = {
    200: openapi.Response(
        description="获取成功",
        schema=ModuleListResponseSerializer,
        examples={
            "application/json": {
                "success": True,
                "data": {
                    "modules": [
                        {
                            "id": 1,
                            "module_name": "用户管理模块",
                            "category": "系统管理",
                            "type": "Standard",
                            "status": "Approved",
                            "created_at": "2024-01-01T00:00:00Z",
                            "updated_at": "2024-01-01T00:00:00Z",
                            "created_by": "admin",
                            "updated_by": "admin",
                            "data_version": 1,
                        }
                    ],
                    "pagination": {
                        "current_page": 1,
                        "total_pages": 10,
                        "total_count": 100,
                        "has_next": True,
                        "has_previous": False,
                    },
                },
            }
        },
    ),
    500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
}

responses_200_detail = {
    200: openapi.Response(
        description="获取成功",
        schema=ModuleDetailResponseSerializer,
        examples={
            "application/json": {
                "success": True,
                "data": {
                    "id": 1,
                    "module_name": "用户管理模块",
                    "category": "系统管理",
                    "type": "Standard",
                    "status": "Approved",
                    "created_at": "2024-01-01T00:00:00Z",
                    "updated_at": "2024-01-01T00:00:00Z",
                    "created_by": "admin",
                    "updated_by": "admin",
                    "data_version": 1,
                },
            }
        },
    ),
    404: openapi.Response(description="模块不存在", schema=ErrorResponseSerializer),
    500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
}

responses_201_created = {
    201: openapi.Response(description="创建成功", schema=ModuleDetailResponseSerializer),
    400: openapi.Response(description="请求参数错误", schema=ErrorResponseSerializer),
    500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
}

responses_200_updated = {
    200: openapi.Response(description="更新成功", schema=ModuleDetailResponseSerializer),
    400: openapi.Response(description="请求参数错误", schema=ErrorResponseSerializer),
    404: openapi.Response(description="模块不存在", schema=ErrorResponseSerializer),
    500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
}

responses_200_deleted = {
    200: openapi.Response(
        description="删除成功",
        schema=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "success": openapi.Schema(type=openapi.TYPE_BOOLEAN, default=True),
                "message": openapi.Schema(type=openapi.TYPE_STRING, description="删除成功消息"),
            },
        ),
    ),
    404: openapi.Response(description="模块不存在", schema=ErrorResponseSerializer),
    500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
}

# 装饰器定义
module_list_get_schema = swagger_auto_schema(
    operation_summary="获取模块列表",
    operation_description="获取模块列表，支持分页、过滤和搜索功能",
    manual_parameters=[
        page_param,
        page_size_param,
        category_param,
        type_param,
        status_param,
        search_param,
    ],
    responses=responses_200_list,
    tags=["模块管理"],
)

module_list_post_schema = swagger_auto_schema(
    operation_summary="创建新模块",
    operation_description="创建一个新的模块",
    request_body=ModuleCreateSerializer,
    responses=responses_201_created,
    tags=["模块管理"],
)

module_detail_get_schema = swagger_auto_schema(
    operation_summary="获取模块详情",
    operation_description="根据模块ID获取详细信息",
    responses=responses_200_detail,
    tags=["模块管理"],
)

module_detail_put_schema = swagger_auto_schema(
    operation_summary="更新模块",
    operation_description="更新指定模块的信息",
    request_body=ModuleUpdateSerializer,
    responses=responses_200_updated,
    tags=["模块管理"],
)

module_detail_delete_schema = swagger_auto_schema(
    operation_summary="删除模块",
    operation_description="删除指定的模块",
    responses=responses_200_deleted,
    tags=["模块管理"],
)

module_search_schema = swagger_auto_schema(
    operation_summary="搜索模块",
    operation_description="高级搜索功能，支持关键词搜索和条件过滤",
    manual_parameters=[query_param, category_param, type_param, status_param],
    responses={
        200: openapi.Response(description="搜索成功", schema=SearchResponseSerializer),
        400: openapi.Response(description="搜索参数错误", schema=ErrorResponseSerializer),
        500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
    },
    tags=["模块搜索"],
)

module_bulk_schema = swagger_auto_schema(
    operation_summary="批量操作",
    operation_description="对多个模块执行批量操作（删除或更新状态）",
    request_body=BulkOperationSerializer,
    responses={
        200: openapi.Response(description="操作成功", schema=BulkOperationResponseSerializer),
        400: openapi.Response(description="请求参数错误", schema=ErrorResponseSerializer),
        500: openapi.Response(description="服务器错误", schema=ErrorResponseSerializer),
    },
    tags=["批量操作"],
)
