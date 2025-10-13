"""
切换日志模式的管理命令
"""

from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "切换开发/生产日志模式"

    def add_arguments(self, parser):
        parser.add_argument(
            "--mode",
            type=str,
            choices=["dev", "prod", "status"],
            default="status",
            help="日志模式: dev(开发模式,简化日志) / prod(生产模式,完整日志) / status(查看当前状态)",
        )

    def handle(self, *args, **options):
        mode = options["mode"]
        settings_file = "DjangoProject1/settings.py"

        if mode == "status":
            current_mode = getattr(settings, "DEVELOPMENT_MODE", True)
            status = "开发模式 (简化日志)" if current_mode else "生产模式 (完整日志)"
            self.stdout.write(self.style.SUCCESS(f"📊 当前日志模式: {status}"))
            return

        # 读取当前设置文件
        with open(settings_file, "r", encoding="utf-8") as f:
            content = f.read()

        if mode == "dev":
            # 切换到开发模式
            new_content = content.replace("DEVELOPMENT_MODE = False", "DEVELOPMENT_MODE = True")
            self.stdout.write(self.style.SUCCESS("🔧 已切换到开发模式 - 简化日志输出"))
            self.stdout.write("   • 禁用 Django 内部调试日志")
            self.stdout.write("   • 禁用自动重载日志")
            self.stdout.write("   • 只显示服务器请求和应用日志")

        elif mode == "prod":
            # 切换到生产模式
            new_content = content.replace("DEVELOPMENT_MODE = True", "DEVELOPMENT_MODE = False")
            self.stdout.write(self.style.SUCCESS("🏭 已切换到生产模式 - 完整日志输出"))
            self.stdout.write("   • 启用完整的 Django 日志")
            self.stdout.write("   • 日志同时输出到文件")
            self.stdout.write("   • 包含详细的调试信息")

        # 写入文件
        if mode in ["dev", "prod"]:
            with open(settings_file, "w", encoding="utf-8") as f:
                f.write(new_content)

            self.stdout.write(self.style.WARNING("\n⚠️  请重启 Django 服务器以应用新的日志配置"))
            self.stdout.write("   python manage.py runserver")
