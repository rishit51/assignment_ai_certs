from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer

class CourseCertificationMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all Course-Certification mappings",
        responses={200: CourseCertificationMappingSerializer(many=True)}
    )
    def get(self, request):
        mappings = CourseCertificationMapping.active.all()
        serializer = CourseCertificationMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new Course-Certification mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={201: CourseCertificationMappingSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseCertificationMappingDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a Course-Certification mapping by ID",
        responses={200: CourseCertificationMappingSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        mapping = get_active_object_or_404(CourseCertificationMapping, pk=pk)
        serializer = CourseCertificationMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a Course-Certification mapping completely by ID",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        mapping = get_active_object_or_404(CourseCertificationMapping, pk=pk)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a Course-Certification mapping by ID",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        mapping = get_active_object_or_404(CourseCertificationMapping, pk=pk)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a Course-Certification mapping by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        mapping = get_active_object_or_404(CourseCertificationMapping, pk=pk)
        mapping.is_active = False
        mapping.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
