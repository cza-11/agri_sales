from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone = models.CharField(max_length=11, blank=True, null=True, verbose_name='手机号')
    address = models.CharField(max_length=200, blank=True, null=True, verbose_name='地址')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='头像')

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户'

    def __str__(self):
        return self.username
