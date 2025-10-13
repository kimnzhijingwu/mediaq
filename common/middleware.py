import json
import logging

from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.http import Http404, JsonResponse

logger = logging.getLogger(__name__)


class APIExceptionMiddleware:
    """API异常处理中间件"""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request, exception):
        """处理视图中抛出的异常"""

        # 只处理API请求（可以根据URL路径或Accept头判断）
        if not self._is_api_request(request):
            return None  # 让Django默认处理非API请求

        # Http404异常
        if isinstance(exception, Http404):
            return JsonResponse({"success": False, "error": "资源不存在"}, status=404)

        # JSON解析错误
        if isinstance(exception, (ValueError, json.JSONDecodeError)):
            return JsonResponse({"success": False, "error": "无效的JSON格式"}, status=400)

        # 数据库完整性错误
        if isinstance(exception, IntegrityError):
            logger.error("数据库完整性错误: %s", str(exception))
            return JsonResponse(
                {"success": False, "error": "数据完整性错误，可能存在重复数据"},
                status=400,
            )

        # 验证错误
        if isinstance(exception, ValidationError):
            logger.error("数据验证错误: %s", str(exception))
            return JsonResponse(
                {"success": False, "error": f"数据验证失败: {str(exception)}"},
                status=400,
            )

        # 其他未处理的异常
        logger.error("API请求异常: %s", str(exception), exc_info=True)
        return JsonResponse({"success": False, "error": "服务器内部错误"}, status=500)

    def _is_api_request(self, request):
        """判断是否为API请求"""
        # 方法1: 根据URL路径判断
        api_paths = ["/api/", "/modules/"]
        if any(request.path.startswith(path) for path in api_paths):
            return True

        # 方法2: 根据Accept头判断
        accept_header = request.META.get("HTTP_ACCEPT", "")
        if "application/json" in accept_header:
            return True

        # 方法3: 根据Content-Type判断
        content_type = request.META.get("CONTENT_TYPE", "")
        if "application/json" in content_type:
            return True

        return False
