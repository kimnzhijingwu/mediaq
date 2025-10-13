# -*- coding: utf-8 -*-

"""from django.contrib.admin import AdminSite"""
from django import forms
from django.contrib import admin

from common.enums import EnumModuleCategory, EnumModuleStatus, EnumModuleType

from . import models


class ModuleAdminForm(forms.ModelForm):
    """Admin form for Module model with customized field selection."""

    class Meta:
        model = models.Module
        fields = ["module_name", "category", "type", "status"]
        widgets = {
            "category": forms.Select(choices=[(e.value, e.value) for e in EnumModuleCategory]),
            "type": forms.Select(choices=[(e.value, e.value) for e in EnumModuleType]),
            "status": forms.Select(choices=[(e.value, e.value) for e in EnumModuleStatus]),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 设置默认值
        if not self.instance.pk:  # 新创建的对象
            self.fields["type"].initial = EnumModuleType.Standard.value
            self.fields["status"].initial = EnumModuleStatus.Approved.value


@admin.register(models.Module)
class ModuleAdmin(admin.ModelAdmin):
    """Admin for Module model."""

    form = ModuleAdminForm
    list_display = ("module_name", "category", "type", "status", "created_at")
    list_filter = ("category", "type", "status")
    search_fields = ("module_name", "category")
    ordering = ("module_name",)

    # 显示需要填写的字段，type和status作为下拉框
    fields = ("module_name", "category", "type", "status")

    def save_model(self, request, obj, form, change):
        # 获取当前用户名
        username = getattr(request.user, "username", "system") if request.user.is_authenticated else "system"

        # 为新创建的对象设置默认值
        if not change:  # 如果是新创建的对象
            if not obj.type:
                obj.type = EnumModuleType.Standard.value
            if not obj.status:
                obj.status = EnumModuleStatus.Approved.value
            if not obj.created_by:
                obj.created_by = username
            if not obj.updated_by:
                obj.updated_by = username
        else:  # 如果是更新对象
            obj.updated_by = username
            # 更新对象时，data_version 在原来基础上 +1
            if hasattr(obj, "data_version"):
                obj.data_version = (obj.data_version or 0) + 1

        super().save_model(request, obj, form, change)
