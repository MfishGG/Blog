# -*- coding: utf-8 -*-
# @Time    : 2020/5/19 22:52
# @Author  : Yu Jiang
# @Email   : 578702639@qq.com
# @File    :serializers

from rest_framework import serializers
from .models import User


class Userserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"
        # fields = ["id", "title", "pub_time"]
        # exclude = ["user"]
        # 分别是所有字段 包含某些字段 排除某些字段