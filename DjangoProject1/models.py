from django.db import models


class Module(models.Model):
    module_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.module_name} ({self.category})"

    class Meta:
        verbose_name = "模块"
        verbose_name_plural = "模块"
