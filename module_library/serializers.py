"""
模块库序列化器 - 用于API文档和数据验证
"""

from rest_framework import serializers

from .models import Module


class ModuleSerializer(serializers.ModelSerializer):
    """模块序列化器"""

    class Meta:
        model = Module
        fields = [
            "id",
            "module_name",
            "category",
            "type",
            "status",
            "created_at",
            "updated_at",
            "created_by",
            "updated_by",
            "data_version",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
            "created_by",
            "updated_by",
            "data_version",
        ]


class ModuleCreateSerializer(serializers.ModelSerializer):
    """模块创建序列化器"""

    class Meta:
        model = Module
        fields = ["module_name", "category", "type", "status"]

    def validate_module_name(self, value):
        """验证模块名唯一性"""
        if Module.objects.filter(module_name=value).exists():
            raise serializers.ValidationError("模块名已存在")
        return value


class ModuleUpdateSerializer(serializers.ModelSerializer):
    """模块更新序列化器"""

    class Meta:
        model = Module
        fields = ["module_name", "category", "type", "status"]

    def validate_module_name(self, value):
        """验证模块名唯一性（排除当前实例）"""
        instance = getattr(self, "instance", None)
        if instance and Module.objects.filter(module_name=value).exclude(pk=instance.pk).exists():
            raise serializers.ValidationError("模块名已存在")
        return value


class PaginationResponseSerializer(serializers.Serializer):
    """分页响应序列化器"""

    current_page = serializers.IntegerField(help_text="当前页码")
    total_pages = serializers.IntegerField(help_text="总页数")
    total_count = serializers.IntegerField(help_text="总记录数")
    has_next = serializers.BooleanField(help_text="是否有下一页")
    has_previous = serializers.BooleanField(help_text="是否有上一页")


class ModuleListItemSerializer(serializers.Serializer):
    """模块列表项序列化器"""

    id = serializers.IntegerField(help_text="模块ID")
    module_name = serializers.CharField(help_text="模块名称")
    category = serializers.CharField(help_text="模块分类")
    type = serializers.CharField(help_text="模块类型")
    status = serializers.CharField(help_text="模块状态")
    created_at = serializers.DateTimeField(help_text="创建时间", allow_null=True)
    updated_at = serializers.DateTimeField(help_text="更新时间", allow_null=True)
    created_by = serializers.CharField(help_text="创建者")
    updated_by = serializers.CharField(help_text="更新者")
    data_version = serializers.IntegerField(help_text="数据版本")


class ModuleListDataSerializer(serializers.Serializer):
    """模块列表数据序列化器"""

    modules = ModuleListItemSerializer(many=True, help_text="模块列表")
    pagination = PaginationResponseSerializer(help_text="分页信息")


class ModuleListResponseSerializer(serializers.Serializer):
    """模块列表响应序列化器"""

    success = serializers.BooleanField(default=True, help_text="请求是否成功")
    data = ModuleListDataSerializer(help_text="响应数据")

    class Meta:
        ref_name = "ModuleListResponse"


class ModuleDetailResponseSerializer(serializers.Serializer):
    """模块详情响应序列化器"""

    success = serializers.BooleanField(default=True, help_text="请求是否成功")
    data = ModuleSerializer(help_text="模块详情数据")

    class Meta:
        ref_name = "ModuleDetailResponse"


class ErrorResponseSerializer(serializers.Serializer):
    """错误响应序列化器"""

    success = serializers.BooleanField(default=False)
    error = serializers.CharField(help_text="错误信息")

    class Meta:
        ref_name = "ErrorResponse"


class BulkOperationSerializer(serializers.Serializer):
    """批量操作序列化器"""

    action = serializers.ChoiceField(
        choices=[("delete", "删除"), ("update_status", "更新状态")],
        help_text="操作类型",
    )
    module_ids = serializers.ListField(child=serializers.IntegerField(), help_text="模块ID列表")
    status = serializers.CharField(required=False, help_text="新状态值（当action为update_status时必填）")

    def validate(self, data):
        """验证批量操作数据"""
        if data["action"] == "update_status" and not data.get("status"):
            raise serializers.ValidationError("更新状态操作需要提供status字段")
        return data


class BulkOperationResponseSerializer(serializers.Serializer):
    """批量操作响应序列化器"""

    success = serializers.BooleanField(default=True, help_text="操作是否成功")
    message = serializers.CharField(help_text="操作结果消息")

    class Meta:
        ref_name = "BulkOperationResponse"


class SuccessResponseSerializer(serializers.Serializer):
    """成功响应序列化器"""

    success = serializers.BooleanField(default=True, help_text="操作是否成功")
    message = serializers.CharField(help_text="成功消息")

    class Meta:
        ref_name = "SuccessResponse"


class SearchDataSerializer(serializers.Serializer):
    """搜索数据序列化器"""

    modules = ModuleListItemSerializer(many=True, help_text="搜索结果模块列表")
    count = serializers.IntegerField(help_text="搜索结果数量")


class SearchResponseSerializer(serializers.Serializer):
    """搜索响应序列化器"""

    success = serializers.BooleanField(default=True, help_text="请求是否成功")
    data = SearchDataSerializer(help_text="搜索结果数据")

    class Meta:
        ref_name = "SearchResponse"
