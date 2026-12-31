from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from tasks.models import project,Task
from tasks.serializers import projectSerializer,TaskSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404


class ProjectListCreateView(APIView):

    def get(self,request):

        data = project.objects.all()

        serializer = projectSerializer(data , many = True)

        return Response(serializer.data,status = status.HTTP_202_ACCEPTED)

    def post(self,request):

        serializer = projectSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Added successfully",status = status.HTTP_201_CREATED)
        
        return Response("invalid data",status=status.HTTP_400_BAD_REQUEST)


class ProjectretrieveUpdateDeleteView(APIView):

    def get_object(self,pk):

        return get_object_or_404(project, id = pk)

    # the method get object is used to get the object of the project with the given id,
    # if not found it will return 404 error


    # to retrieve a specific object from the model project 

    def get(self,request,pk):

        data =  self.get_object(pk)
        serializer = projectSerializer(data)
        return Response(serializer.data,status=status.HTTP_200_OK)


    def delete(self,request.pk):

        data = self.get_object(pk)
        
        data.delete()


