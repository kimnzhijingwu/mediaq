import logging

from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from common.enums import EnumModuleStatus, EnumModuleType

from .models import Module
from .serializers import (
    BulkOperationResponseSerializer,
    ErrorResponseSerializer,
    ModuleDetailResponseSerializer,
    ModuleListResponseSerializer,
    ModuleUpdateSerializer,
    SearchResponseSerializer,
    SuccessResponseSerializer,
)
from .swagger_examples import (
    BULK_DELETE_EXAMPLE,
    BULK_OPERATION_EXAMPLE,
    BULK_UPDATE_STATUS_EXAMPLE,
    CREATE_MODULE_EXAMPLE,
    ERROR_RESPONSE_EXAMPLE,
    MODULE_DETAIL_EXAMPLE,
    MODULE_LIST_EXAMPLE,
    SEARCH_RESPONSE_EXAMPLE,
)

logger = logging.getLogger(__name__)


@method_decorator(csrf_exempt, name="dispatch")
class ModuleListCreateView(APIView):
    """模块列表和创建视图 - RESTful API"""

    authentication_classes = []  # 禁用认证
    permission_classes = []  # 禁用权限检查

    @swagger_auto_schema(
        operation_description="获取模块列表",
        manual_parameters=[
            openapi.Parameter("page", openapi.IN_QUERY, description="页码", type=openapi.TYPE_INTEGER),
            openapi.Parameter(
                "page_size",
                openapi.IN_QUERY,
                description="每页数量",
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                "category",
                openapi.IN_QUERY,
                description="分类过滤",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "type",
                openapi.IN_QUERY,
                description="类型过滤",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "status",
                openapi.IN_QUERY,
                description="状态过滤",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "search",
                openapi.IN_QUERY,
                description="搜索关键词",
                type=openapi.TYPE_STRING,
            ),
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
    def get(self, request):
        """获取模块列表 - 支持分页和过滤"""
        # 获取查询参数
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))
        category = request.GET.get("category")
        module_type = request.GET.get("type")
        status = request.GET.get("status")
        search = request.GET.get("search")

        # 构建查询条件
        queryset = Module.objects.all()

        if category:
            queryset = queryset.filter(category=category)
        if module_type:
            queryset = queryset.filter(type=module_type)
        if status:
            queryset = queryset.filter(status=status)
        if search:
            queryset = queryset.filter(Q(module_name__icontains=search) | Q(category__icontains=search))

        # 排序
        queryset = queryset.order_by("-created_at")

        # 分页
        paginator = Paginator(queryset, page_size)
        page_obj = paginator.get_page(page)

        # 序列化数据
        modules = []
        for module in page_obj:
            modules.append(
                {
                    "id": module.id,
                    "module_name": module.module_name,
                    "category": module.category,
                    "type": module.type,
                    "status": module.status,
                    "created_at": (module.created_at.isoformat() if module.created_at else None),
                    "updated_at": (module.updated_at.isoformat() if module.updated_at else None),
                    "created_by": module.created_by,
                    "updated_by": module.updated_by,
                    "data_version": getattr(module, "data_version", 1),
                }
            )

        return Response(
            {
                "success": True,
                "data": {
                    "modules": modules,
                    "pagination": {
                        "current_page": page_obj.number,
                        "total_pages": paginator.num_pages,
                        "total_count": paginator.count,
                        "has_next": page_obj.has_next(),
                        "has_previous": page_obj.has_previous(),
                    },
                },
            }
        )

    @swagger_auto_schema(
        operation_description="创建新模块",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "module_name": openapi.Schema(type=openapi.TYPE_STRING, description="模块名称"),
                "category": openapi.Schema(type=openapi.TYPE_STRING, description="模块分类"),
                "type": openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description="模块类型",
                    enum=["Standard", "Custom"],
                ),
                "status": openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description="模块状态",
                    enum=["Draft", "Approved", "Deprecated"],
                ),
            },
            required=["module_name", "category"],
            example=CREATE_MODULE_EXAMPLE,
        ),
        responses={
            201: openapi.Response(
                description="创建模块成功",
                schema=ModuleDetailResponseSerializer,
                examples={"application/json": MODULE_DETAIL_EXAMPLE},
            ),
            400: openapi.Response(
                description="请求参数错误",
                schema=ErrorResponseSerializer,
                examples={"application/json": ERROR_RESPONSE_EXAMPLE},
            ),
        },
    )
    def post(self, request):
        """创建新模块"""
        data = request.data

        # 验证必填字段
        required_fields = ["module_name", "category"]
        for field in required_fields:
            if not data.get(field):
                return Response(
                    {"success": False, "error": f"缺少必填字段: {field}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        # 检查模块名是否已存在
        if Module.objects.filter(module_name=data["module_name"]).exists():
            return Response(
                {"success": False, "error": "模块名已存在"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 创建模块
        module = Module.objects.create(
            module_name=data["module_name"],
            category=data["category"],
            type=data.get("type", EnumModuleType.Standard.value),
            status=data.get("status", EnumModuleStatus.Approved.value),
            created_by=getattr(request.user, "username", "system"),
            updated_by=getattr(request.user, "username", "system"),
        )

        # 设置 data_version
        if hasattr(module, "data_version"):
            module.data_version = 1
            module.save()

        return Response(
            {
                "success": True,
                "data": {
                    "id": module.id,
                    "module_name": module.module_name,
                    "category": module.category,
                    "type": module.type,
                    "status": module.status,
                    "created_at": module.created_at.isoformat(),
                    "data_version": getattr(module, "data_version", 1),
                },
            },
            status=status.HTTP_201_CREATED,
        )


@method_decorator(csrf_exempt, name="dispatch")
class ModuleDetailView(APIView):
    """模块详情视图 - 支持查看、更新、删除"""

    authentication_classes = []  # 禁用认证
    permission_classes = []  # 禁用权限检查

    @swagger_auto_schema(
        operation_description="获取模块详情",
        responses={
            200: openapi.Response(
                description="获取模块详情成功",
                schema=ModuleDetailResponseSerializer,
                examples={"application/json": MODULE_DETAIL_EXAMPLE},
            ),
            404: openapi.Response(
                description="模块不存在",
                schema=ErrorResponseSerializer,
                examples={"application/json": {"success": False, "error": "模块不存在"}},
            ),
        },
    )
    def get(self, request, pk):
        """获取模块详情"""
        module = get_object_or_404(Module, pk=pk)

        return Response(
            {
                "success": True,
                "data": {
                    "id": module.id,
                    "module_name": module.module_name,
                    "category": module.category,
                    "type": module.type,
                    "status": module.status,
                    "created_at": (module.created_at.isoformat() if module.created_at else None),
                    "updated_at": (module.updated_at.isoformat() if module.updated_at else None),
                    "created_by": module.created_by,
                    "updated_by": module.updated_by,
                    "data_version": getattr(module, "data_version", 1),
                },
            }
        )

    @swagger_auto_schema(
        operation_description="更新模块",
        request_body=ModuleUpdateSerializer,
        responses={
            200: ModuleDetailResponseSerializer,
            400: ErrorResponseSerializer,
            404: ErrorResponseSerializer,
        },
    )
    def put(self, request, pk):
        """更新模块"""
        module = get_object_or_404(Module, pk=pk)
        data = request.data

        # 更新字段
        if "module_name" in data:
            # 检查新名称是否与其他模块冲突
            if Module.objects.filter(module_name=data["module_name"]).exclude(pk=pk).exists():
                return Response(
                    {"success": False, "error": "模块名已存在"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            module.module_name = data["module_name"]

        if "category" in data:
            module.category = data["category"]
        if "type" in data:
            module.type = data["type"]
        if "status" in data:
            module.status = data["status"]

        # 更新元数据
        module.updated_by = getattr(request.user, "username", "system")

        # 更新 data_version
        if hasattr(module, "data_version"):
            module.data_version = (module.data_version or 0) + 1

        module.save()

        return Response(
            {
                "success": True,
                "data": {
                    "id": module.id,
                    "module_name": module.module_name,
                    "category": module.category,
                    "type": module.type,
                    "status": module.status,
                    "updated_at": module.updated_at.isoformat(),
                    "updated_by": module.updated_by,
                    "data_version": getattr(module, "data_version", 1),
                },
            }
        )

    @swagger_auto_schema(
        operation_description="删除模块",
        responses={200: SuccessResponseSerializer, 404: ErrorResponseSerializer},
    )
    def delete(self, request, pk):
        """删除模块"""
        module = get_object_or_404(Module, pk=pk)
        module_name = module.module_name
        module.delete()

        return Response({"success": True, "message": f'模块 "{module_name}" 已成功删除'})


@method_decorator(csrf_exempt, name="dispatch")
class ModuleSearchView(APIView):
    """模块搜索视图"""

    authentication_classes = []  # 禁用认证
    permission_classes = []  # 禁用权限检查

    @swagger_auto_schema(
        operation_description="高级搜索模块",
        manual_parameters=[
            openapi.Parameter(
                "q",
                openapi.IN_QUERY,
                description="搜索关键词",
                type=openapi.TYPE_STRING,
                required=True,
            ),
            openapi.Parameter(
                "category",
                openapi.IN_QUERY,
                description="分类过滤",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "type",
                openapi.IN_QUERY,
                description="类型过滤",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "status",
                openapi.IN_QUERY,
                description="状态过滤",
                type=openapi.TYPE_STRING,
            ),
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
                examples={
                    "application/json": {
                        "success": False,
                        "error": "搜索关键词不能为空",
                    }
                },
            ),
        },
    )
    def get(self, request):
        """高级搜索"""
        query = request.GET.get("q", "")
        category = request.GET.get("category")
        module_type = request.GET.get("type")
        status = request.GET.get("status")

        if not query:
            return Response(
                {"success": False, "error": "搜索关键词不能为空"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 构建搜索条件
        search_conditions = Q(module_name__icontains=query) | Q(category__icontains=query)

        queryset = Module.objects.filter(search_conditions)

        if category:
            queryset = queryset.filter(category=category)
        if module_type:
            queryset = queryset.filter(type=module_type)
        if status:
            queryset = queryset.filter(status=status)

        modules = []
        for module in queryset[:50]:  # 限制返回50条结果
            modules.append(
                {
                    "id": module.id,
                    "module_name": module.module_name,
                    "category": module.category,
                    "type": module.type,
                    "status": module.status,
                    "created_at": (module.created_at.isoformat() if module.created_at else None),
                }
            )

        return Response({"success": True, "data": {"modules": modules, "count": len(modules)}})


@method_decorator(csrf_exempt, name="dispatch")
class ModuleBulkView(APIView):
    """批量操作视图"""

    authentication_classes = []  # 禁用认证
    permission_classes = []  # 禁用权限检查

    @swagger_auto_schema(
        operation_description="批量操作模块",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "action": openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description="操作类型",
                    enum=["delete", "update_status"],
                ),
                "module_ids": openapi.Schema(
                    type=openapi.TYPE_ARRAY,
                    items=openapi.Schema(type=openapi.TYPE_INTEGER),
                    description="模块ID列表",
                ),
                "status": openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description="新状态值（当action为update_status时必填）",
                    enum=["Draft", "Approved", "Deprecated"],
                ),
            },
            required=["action", "module_ids"],
            examples={
                "批量删除": BULK_DELETE_EXAMPLE,
                "批量更新状态": BULK_UPDATE_STATUS_EXAMPLE,
            },
        ),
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
    def post(self, request):
        """批量操作"""
        data = request.data
        action = data.get("action")
        module_ids = data.get("module_ids", [])

        if not action or not module_ids:
            return Response(
                {"success": False, "error": "缺少操作类型或模块ID列表"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        modules = Module.objects.filter(id__in=module_ids)

        if action == "delete":
            count = modules.count()
            modules.delete()
            return Response({"success": True, "message": f"成功删除 {count} 个模块"})

        elif action == "update_status":
            new_status = data.get("status")
            if not new_status:
                return Response(
                    {"success": False, "error": "缺少新状态值"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            count = modules.update(
                status=new_status,
                updated_by=getattr(request.user, "username", "system"),
            )

            # 更新 data_version
            for module in modules:
                if hasattr(module, "data_version"):
                    module.data_version = (module.data_version or 0) + 1
                    module.save(update_fields=["data_version"])

            return Response({"success": True, "message": f"成功更新 {count} 个模块的状态"})

        else:
            return Response(
                {"success": False, "error": f"不支持的操作类型: {action}"},
                status=status.HTTP_400_BAD_REQUEST,
            )
