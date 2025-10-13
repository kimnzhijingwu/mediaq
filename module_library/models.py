from django.db import models

from common.models import BaseModel

# Create your models here.


class Module(BaseModel):
    """模块模型"""

    module_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    # 显式声明 objects 管理器以避免 Pylint 警告
    objects = models.Manager()

    class Meta:
        db_table = "module"

    def __str__(self):
        return str(self.module_name or "")
