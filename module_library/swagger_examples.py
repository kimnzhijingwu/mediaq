"""
Swagger 文档示例数据
"""

# 模块列表响应示例
MODULE_LIST_EXAMPLE = {
    "success": True,
    "data": {
        "modules": [
            {
                "id": 1,
                "module_name": "用户管理模块",
                "category": "系统管理",
                "type": "Standard",
                "status": "Approved",
                "created_at": "2024-01-01T10:00:00Z",
                "updated_at": "2024-01-02T15:30:00Z",
                "created_by": "admin",
                "updated_by": "admin",
                "data_version": 1,
            },
            {
                "id": 2,
                "module_name": "权限控制模块",
                "category": "系统管理",
                "type": "Standard",
                "status": "Approved",
                "created_at": "2024-01-01T11:00:00Z",
                "updated_at": "2024-01-03T09:15:00Z",
                "created_by": "admin",
                "updated_by": "developer",
                "data_version": 2,
            },
            {
                "id": 3,
                "module_name": "数据统计模块",
                "category": "数据分析",
                "type": "Custom",
                "status": "Draft",
                "created_at": "2024-01-02T14:20:00Z",
                "updated_at": "2024-01-02T16:45:00Z",
                "created_by": "developer",
                "updated_by": "developer",
                "data_version": 1,
            },
        ],
        "pagination": {
            "current_page": 1,
            "total_pages": 5,
            "total_count": 45,
            "has_next": True,
            "has_previous": False,
        },
    },
}

# 模块详情响应示例
MODULE_DETAIL_EXAMPLE = {
    "success": True,
    "data": {
        "id": 1,
        "module_name": "用户管理模块",
        "category": "系统管理",
        "type": "Standard",
        "status": "Approved",
        "created_at": "2024-01-01T10:00:00Z",
        "updated_at": "2024-01-02T15:30:00Z",
        "created_by": "admin",
        "updated_by": "admin",
        "data_version": 1,
    },
}

# 搜索响应示例
SEARCH_RESPONSE_EXAMPLE = {
    "success": True,
    "data": {
        "modules": [
            {
                "id": 1,
                "module_name": "用户管理模块",
                "category": "系统管理",
                "type": "Standard",
                "status": "Approved",
                "created_at": "2024-01-01T10:00:00Z",
                "updated_at": None,
                "created_by": "admin",
                "updated_by": "admin",
                "data_version": 1,
            },
            {
                "id": 5,
                "module_name": "用户权限模块",
                "category": "系统管理",
                "type": "Standard",
                "status": "Approved",
                "created_at": "2024-01-03T08:30:00Z",
                "updated_at": None,
                "created_by": "admin",
                "updated_by": "admin",
                "data_version": 1,
            },
        ],
        "count": 2,
    },
}

# 批量操作响应示例
BULK_OPERATION_EXAMPLE = {
    "success": True,
    "message": "成功删除 3 个模块",
}

# 成功响应示例
SUCCESS_RESPONSE_EXAMPLE = {
    "success": True,
    "message": '模块 "用户管理模块" 已成功删除',
}

# 错误响应示例
ERROR_RESPONSE_EXAMPLE = {
    "success": False,
    "error": "模块名已存在",
}

# 创建模块请求示例
CREATE_MODULE_EXAMPLE = {
    "module_name": "新模块名称",
    "category": "业务模块",
    "type": "Standard",
    "status": "Draft",
}

# 更新模块请求示例
UPDATE_MODULE_EXAMPLE = {
    "module_name": "更新后的模块名称",
    "category": "系统管理",
    "type": "Custom",
    "status": "Approved",
}

# 批量操作请求示例
BULK_DELETE_EXAMPLE = {
    "action": "delete",
    "module_ids": [1, 2, 3],
}

BULK_UPDATE_STATUS_EXAMPLE = {
    "action": "update_status",
    "module_ids": [4, 5, 6],
    "status": "Approved",
}
