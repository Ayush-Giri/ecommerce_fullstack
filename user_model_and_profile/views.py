from django.shortcuts import render
from rest_framework.viewsets import GenericViewSet, ModelViewSet, ViewSet
from rest_framework.mixins import CreateModelMixin
from user_model_and_profile.serializers import UserSerializer
from user_model_and_profile.models import CustomUser
from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import check_password

# Create your views here.


class CreateUser(CreateModelMixin, GenericViewSet):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()



class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user, context={"request": request})
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )
    
    def patch(self, request):
        user = request.user
        serializer = UserSerializer(user, data=request.data, context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "user updated successfully"},
                status=status.HTTP_200_OK
            )
        

class ChangePasswordView(APIView):
    permission_classes = [permissions.IsAuthenticated]


    def patch(self, request):
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')
        if check_password(old_password, request.user.password):
            request.user.set_password(new_password)
            return Response(
                {"message": "password changed successfully"},
                status=status.HTTP_200_OK
            )
        return Response(
            {"message": "incorrect password"},
            status=status.HTTP_400_BAD_REQUEST
        )
        




