# Django API

## Overview
This is a Django REST Framework API for managing Vendors, Products, Courses, Certifications, and their hierarchical mappings (Vendor→Product, Product→Course, Course→Certification).

## Prerequisites
- Python 3.8 or higher
- Git (optional, for cloning)

## Quick Setup (Windows)

1. **Navigate to project directory:**
   ```
   cd app
   ```

2. **Create virtual environment:**
   ```
   python -m venv venv
   ```

3. **Activate virtual environment:**
   ```
   venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```
   pip install -r req.txt
   ```

5. **Apply database migrations:**
   ```
   python manage.py migrate
   ```

6. **Seed initial data:**
   ```
   python manage.py seed_data
   ```
   This creates sample Vendors (V001, V002), Products (P001, P002), Courses (C001, C002), Certifications (CERT001, CERT002), and their mappings.

7. **Start development server:**
   ```
   python manage.py runserver
   ```

   API will be available at `http://127.0.0.1:8000/`.

## Model Relationships
```
Vendor → Product (via VendorProductMapping)
     ↓
Product → Course (via ProductCourseMapping)
       ↓
Course → Certification (via CourseCertificationMapping)
```

## Installed Apps
```
'vendor',
'product',
'course',
'certification',
'vendor_product_mapping',
'product_course_mapping',
'course_ceritification_mapping',
'core'
```

## API Usage Examples

**Swagger Documentation:** http://127.0.0.1:8000/swagger/

**List Vendors:**
```
GET http://127.0.0.1:8000/api/vendors/
```

**Create Vendor:**
```
POST http://127.0.0.1:8000/api/vendors/
Content-Type: application/json

{
    "code": "V003",
    "name": "New Vendor",
    "description": "Description"
}
```

**Get Certification by ID:**
```
GET http://127.0.0.1:8000/api/certifications/1/
```

**List Vendor-Product Mappings:**
```
GET http://127.0.0.1:8000/api/vendor-product-mappings/
```

**API Base Paths:**
- Vendors: `/api/vendors/`
- Products: `/api/products/`  
- Courses: `/api/courses/`
- Certifications: `/api/certifications/`
- VendorProductMappings: `/api/vendor-product-mappings/`
- ProductCourseMappings: `/api/product-course-mappings/`
- CourseCertificationMappings: `/api/course-certification-mappings/`


