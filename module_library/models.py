from django.db import models

from common.models import BaseModel


# Create your models here.


class Module(BaseModel):
    module_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    class Meta:
        db_table = "module"
