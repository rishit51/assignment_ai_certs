from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer

class ProductCourseMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all Product-Course mappings",
        responses={200: ProductCourseMappingSerializer(many=True)}
    )
    def get(self, request):
        mappings = ProductCourseMapping.active.all()
        serializer = ProductCourseMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new Product-Course mapping",
        request_body=ProductCourseMappingSerializer,
        responses={201: ProductCourseMappingSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProductCourseMappingDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a Product-Course mapping by ID",
        responses={200: ProductCourseMappingSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        mapping = get_active_object_or_404(ProductCourseMapping, pk=pk)
        serializer = ProductCourseMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a Product-Course mapping completely by ID",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        mapping = get_active_object_or_404(ProductCourseMapping, pk=pk)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a Product-Course mapping by ID",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        mapping = get_active_object_or_404(ProductCourseMapping, pk=pk)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a Product-Course mapping by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        mapping = get_active_object_or_404(ProductCourseMapping, pk=pk)
        mapping.is_active = False
        mapping.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
