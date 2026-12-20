"""
URL configuration for hospital_api project.

Django checks this file to find the url pattern of each request,
then the url directs the request to its view.
"""
from django.contrib import admin
from django.urls import path, include
from hospital import views

from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


# Viewsets -> the router generates the URLs automatically
router = DefaultRouter()

router.register('doctors', views.DoctorViewSet)
router.register('appointments', views.AppointmentViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),

    # FBV static data (no models, no restframework)
    path('FBV/', views.FBV),

    # FBV data from models (no restframework)
    path('get_all_patients/', views.get_all_patients),
    path('get_all_doctors/', views.get_all_doctors),
    path('get_patient_by_name/<str:name>/', views.get_patient_by_name),

    # GET POST using restframework
    path('FBV_get_post_patient/', views.FBV_get_post_patient),

    # GET-PK PUT DELETE using restframework
    path('FBV_getby_put_delete_patient/<int:pk>/', views.FBV_getby_put_delete_patient),

    # viewsets
    path('viewset/', include(router.urls)),

    # 1- Book an appointment
    path('FBV_book_appointment/', views.FBV_book_appointment),

    # 2- Schedule an appointment (Pending -> Scheduled)
    path('schedule_appointment/<int:pk>/', views.schedule_appointment),

    # 3- Complete an appointment (Scheduled -> Completed)
    path('complete_appointment/<int:pk>/', views.complete_appointment),

    # 4- List the patients of a specific doctor
    path('doctor_patients/<int:pk>/', views.doctor_patients),

    # 5- List the pending appointments
    path('pending_appointments/', views.pending_appointments),

    # Token auth (the URL where the user hits to claim his token)
    path('api_token/', obtain_auth_token),

    # API documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
