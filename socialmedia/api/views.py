from django.shortcuts import render
from api.models import *
from api.serializers import *
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
# Create your views here.


class SignupViewSet(ViewSet):
    def create(self,request):
        dser=UserSerializer(data=request.data)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    

class PostViewSet(ViewSet):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    def create(self,request):
        print(request.user)
        dser=PostSerializer(data=request.data)
        if dser.is_valid():
            dser.save(user=request.user)
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def list(self,request):
        ser=PostSerializer(Post.objects.filter(user=request.user),nany=True)
        return Response(data=ser.data,status=status.HTTP_200_OK)
    def update(self,request,pk=0):
        post=Post.objects.get(id=pk)
        dser=PostSerializer(data=request.data,instance=post)
        if dser.is_valid():
            dser.save()
            return Response(data=dser.data,status=status.HTTP_201_CREATED)
        return Response(data=dser.errors,status=status.HTTP_400_BAD_REQUEST)
    def destroy(self,request,pk=0):
        Post.objects.get(id=pk).delete()
        return Response(data={"msg":"deleted"},status=status.HTTP_200_OK)
    def retrieve(self,request,pk=0):
        ser=PostSerializer(Post.objects.get(id=pk))
        return Response(data=ser.data,status=status.HTTP_200_OK)