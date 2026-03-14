from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Course
from .serializers import CourseSerializer

class CourseListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all courses or filter by product_id",
        manual_parameters=[
            openapi.Parameter('product_id', openapi.IN_QUERY, description="Filter courses by product ID", type=openapi.TYPE_INTEGER)
        ],
        responses={200: CourseSerializer(many=True)}
    )
    def get(self, request):
        product_id = request.query_params.get('product_id')
        if product_id:
            courses = Course.active.filter(
                product_mappings__parent_product_id=product_id,
                product_mappings__is_active=True
            ).distinct()
        else:
            courses = Course.active.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new course",
        request_body=CourseSerializer,
        responses={201: CourseSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a course by ID",
        responses={200: CourseSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        course = get_active_object_or_404(Course, pk=pk)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a course completely by ID",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        course = get_active_object_or_404(Course, pk=pk)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a course by ID",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        course = get_active_object_or_404(Course, pk=pk)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        course = get_active_object_or_404(Course, pk=pk)
        course.is_active = False
        course.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
