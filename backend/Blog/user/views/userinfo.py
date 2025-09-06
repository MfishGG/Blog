# -*- coding: utf-8 -*-
# @Time    : 2020/5/19 22:55
# @Author  : Yu Jiang
# @Email   : 578702639@qq.com
# @File    :userinfo
from rest_framework import viewsets, status
from rest_framework.response import Response
from ..models import User
from ..serializers import Userserializer
from rest_framework.decorators import action

class UserViewset(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all().order_by('-creat_time')
    serializer_class = Userserializer

    @action(methods=['get'],detail=False)
    def get_userinfo(self, request):
        username = request.GET.get("username")
        if username:
            userinfo = self.get_queryset().filter(username=username).first()
            return Response(data=Userserializer(userinfo).data, status=status.HTTP_200_OK)
        else:
            return Response(data={'msg':'this username is not exit'}, status=status.HTTP_400_BAD_REQUEST)