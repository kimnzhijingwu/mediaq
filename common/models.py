from django.db import models

# Create your models here.


class BaseModel(models.Model):
    id = models.BigAutoField(primary_key=True)  # 主键
    created_at = models.DateTimeField(auto_now_add=True)  # 创建时间
    updated_at = models.DateTimeField(auto_now=True)  # 更新时间
    created_by = models.CharField(max_length=100)  # 创建人
    updated_by = models.CharField(max_length=100)  # 更新人
    data_version = models.IntegerField(default=1)  # 数据版本
    is_deleted = models.BooleanField(default=False)  # 是否删除

    class Meta:
        abstract = True
