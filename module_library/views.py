"""
模块库视图 - DRF标准风格
"""

import logging

from django.db.models import Q

from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import filters, status
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from common.enums import EnumModuleStatus, EnumModuleType

from .models import Module
from .serializers import (
    BulkOperationResponseSerializer,
    BulkOperationSerializer,
    ErrorResponseSerializer,
    ModuleCreateSerializer,
    ModuleListResponseSerializer,
    ModuleSerializer,
    ModuleUpdateSerializer,
    SearchResponseSerializer,
)
from .swagger_examples import (
    BULK_OPERATION_EXAMPLE,
    ERROR_RESPONSE_EXAMPLE,
    MODULE_DETAIL_EXAMPLE,
    MODULE_LIST_EXAMPLE,
    SEARCH_RESPONSE_EXAMPLE,
)

logger = logging.getLogger(__name__)


class ModulePagination(PageNumberPagination):
    """自定义分页器"""

    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

    def get_paginated_response(self, data):
        return Response(
            {
                "success": True,
                "data": {
                    "modules": data,
                    "pagination": {
                        "current_page": self.page.number,
                        "total_pages": self.page.paginator.num_pages,
                        "total_count": self.page.paginator.count,
                        "has_next": self.page.has_next(),
                        "has_previous": self.page.has_previous(),
                    },
                },
            }
        )


class ModuleFilter:
    """模块过滤器"""

    @staticmethod
    def filter_queryset(queryset, params):
        """根据参数过滤查询集"""
        category = params.get("category")
        module_type = params.get("type")
        status = params.get("status")
        search = params.get("search")

        if category:
            queryset = queryset.filter(category=category)
        if module_type:
            queryset = queryset.filter(type=module_type)
        if status:
            queryset = queryset.filter(status=status)
        if search:
            queryset = queryset.filter(Q(module_name__icontains=search) | Q(category__icontains=search))

        return queryset.order_by("-created_at")


class ModuleViewSet(ModelViewSet):
    """模块ViewSet - DRF标准风格"""

    queryset = Module.objects.all()
    serializer_class = ModuleSerializer
    pagination_class = ModulePagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category", "type", "status"]
    search_fields = ["module_name", "category"]
    ordering_fields = ["created_at", "updated_at", "module_name"]
    ordering = ["-created_at"]

    # 禁用认证和权限检查
    authentication_classes: list = []
    permission_classes: list = []

    def get_serializer_class(self):
        """根据动作选择序列化器"""
        if self.action == "create":
            return ModuleCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return ModuleUpdateSerializer
        return ModuleSerializer

    def get_queryset(self):
        """获取查询集"""
        queryset = super().get_queryset()
        # 应用自定义过滤
        return ModuleFilter.filter_queryset(queryset, self.request.query_params)

    @swagger_auto_schema(
        operation_description="获取模块列表",
        manual_parameters=[
            openapi.Parameter("page", openapi.IN_QUERY, description="页码", type=openapi.TYPE_INTEGER),
            openapi.Parameter("page_size", openapi.IN_QUERY, description="每页数量", type=openapi.TYPE_INTEGER),
            openapi.Parameter("category", openapi.IN_QUERY, description="分类过滤", type=openapi.TYPE_STRING),
            openapi.Parameter("type", openapi.IN_QUERY, description="类型过滤", type=openapi.TYPE_STRING),
            openapi.Parameter("status", openapi.IN_QUERY, description="状态过滤", type=openapi.TYPE_STRING),
            openapi.Parameter("search", openapi.IN_QUERY, description="搜索关键词", type=openapi.TYPE_STRING),
        ],
        responses={
            200: openapi.Response(
                description="获取模块列表成功",
                schema=ModuleListResponseSerializer,
                examples={"application/json": MODULE_LIST_EXAMPLE},
            ),
            400: openapi.Response(
                description="请求参数错误",
                schema=ErrorResponseSerializer,
                examples={"application/json": ERROR_RESPONSE_EXAMPLE},
            ),
        },
    )
    def list(self, request, *args, **kwargs):
        """获取模块列表"""
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="创建新模块",
        request_body=ModuleCreateSerializer,
        responses={
            201: openapi.Response(
                description="创建模块成功",
                schema=ModuleSerializer,
                examples={"application/json": MODULE_DETAIL_EXAMPLE},
            ),
            400: openapi.Response(
                description="请求参数错误",
                schema=ErrorResponseSerializer,
                examples={"application/json": ERROR_RESPONSE_EXAMPLE},
            ),
        },
    )
    def create(self, request, *args, **kwargs):
        """创建新模块"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # 创建模块实例
        module = serializer.save(
            created_by=getattr(request.user, "username", "system"),
            updated_by=getattr(request.user, "username", "system"),
        )

        # 设置默认值
        if not hasattr(module, "type") or not module.type:
            module.type = EnumModuleType.Standard.value
        if not hasattr(module, "status") or not module.status:
            module.status = EnumModuleStatus.Approved.value
        if hasattr(module, "data_version"):
            module.data_version = 1

        module.save()

        # 返回创建的模块数据
        response_serializer = ModuleSerializer(module)
        return Response({"success": True, "data": response_serializer.data}, status=status.HTTP_201_CREATED)

    @swagger_auto_schema(
        operation_description="获取模块详情",
        responses={
            200: openapi.Response(
                description="获取模块详情成功",
                schema=ModuleSerializer,
                examples={"application/json": MODULE_DETAIL_EXAMPLE},
            ),
            404: openapi.Response(
                description="模块不存在",
                schema=ErrorResponseSerializer,
            ),
        },
    )
    def retrieve(self, request, *args, **kwargs):
        """获取模块详情"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({"success": True, "data": serializer.data})

    @swagger_auto_schema(
        operation_description="更新模块",
        request_body=ModuleUpdateSerializer,
        responses={
            200: ModuleSerializer,
            400: ErrorResponseSerializer,
            404: ErrorResponseSerializer,
        },
    )
    def update(self, request, *args, **kwargs):
        """更新模块"""
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)

        # 更新模块
        module = serializer.save(updated_by=getattr(request.user, "username", "system"))

        # 更新版本号
        if hasattr(module, "data_version"):
            module.data_version = (module.data_version or 0) + 1
            module.save(update_fields=["data_version"])

        response_serializer = ModuleSerializer(module)
        return Response({"success": True, "data": response_serializer.data})

    @swagger_auto_schema(
        operation_description="删除模块",
        responses={
            200: openapi.Response(
                description="删除成功", examples={"application/json": {"success": True, "message": "模块已成功删除"}}
            ),
            404: ErrorResponseSerializer,
        },
    )
    def destroy(self, request, *args, **kwargs):
        """删除模块"""
        instance = self.get_object()
        module_name = instance.module_name
        self.perform_destroy(instance)
        return Response({"success": True, "message": f'模块 "{module_name}" 已成功删除'})

    @swagger_auto_schema(
        operation_description="高级搜索模块",
        manual_parameters=[
            openapi.Parameter("q", openapi.IN_QUERY, description="搜索关键词", type=openapi.TYPE_STRING, required=True),
            openapi.Parameter("category", openapi.IN_QUERY, description="分类过滤", type=openapi.TYPE_STRING),
            openapi.Parameter("type", openapi.IN_QUERY, description="类型过滤", type=openapi.TYPE_STRING),
            openapi.Parameter("status", openapi.IN_QUERY, description="状态过滤", type=openapi.TYPE_STRING),
        ],
        responses={
            200: openapi.Response(
                description="搜索成功",
                schema=SearchResponseSerializer,
                examples={"application/json": SEARCH_RESPONSE_EXAMPLE},
            ),
            400: openapi.Response(
                description="搜索参数错误",
                schema=ErrorResponseSerializer,
            ),
        },
    )
    @action(detail=False, methods=["get"], url_path="search")
    def search(self, request):
        """高级搜索"""
        query = request.query_params.get("q", "")
        if not query:
            return Response(
                {"success": False, "error": "搜索关键词不能为空"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 构建搜索条件
        search_conditions = Q(module_name__icontains=query) | Q(category__icontains=query)
        queryset = self.get_queryset().filter(search_conditions)

        # 应用其他过滤条件
        queryset = ModuleFilter.filter_queryset(queryset, request.query_params)

        # 限制返回结果数量
        modules = queryset[:50]

        # 序列化数据
        serializer = ModuleSerializer(modules, many=True)

        return Response({"success": True, "data": {"modules": serializer.data, "count": len(serializer.data)}})

    @swagger_auto_schema(
        operation_description="批量操作模块",
        request_body=BulkOperationSerializer,
        responses={
            200: openapi.Response(
                description="批量操作成功",
                schema=BulkOperationResponseSerializer,
                examples={"application/json": BULK_OPERATION_EXAMPLE},
            ),
            400: openapi.Response(
                description="请求参数错误",
                schema=ErrorResponseSerializer,
                examples={"application/json": ERROR_RESPONSE_EXAMPLE},
            ),
        },
    )
    @action(detail=False, methods=["post"], url_path="bulk")
    def bulk_operations(self, request):
        """批量操作"""
        serializer = BulkOperationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        action_type = serializer.validated_data["action"]
        module_ids = serializer.validated_data["module_ids"]

        modules = Module.objects.filter(id__in=module_ids)

        if action_type == "delete":
            count = modules.count()
            modules.delete()
            return Response({"success": True, "message": f"成功删除 {count} 个模块"})

        elif action_type == "update_status":
            new_status = serializer.validated_data["status"]
            count = modules.update(
                status=new_status,
                updated_by=getattr(request.user, "username", "system"),
            )

            # 更新版本号
            for module in modules:
                if hasattr(module, "data_version"):
                    module.data_version = (module.data_version or 0) + 1
                    module.save(update_fields=["data_version"])

            return Response({"success": True, "message": f"成功更新 {count} 个模块的状态"})

        return Response(
            {"success": False, "error": f"不支持的操作类型: {action_type}"},
            status=status.HTTP_400_BAD_REQUEST,
        )
