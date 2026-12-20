from django.shortcuts import render, get_object_or_404
from django.http.response import JsonResponse

from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.authentication import BasicAuthentication, TokenAuthentication
from rest_framework.permissions import IsAuthenticated, IsAdminUser

# API documentation: tells Swagger which serializer each FBV uses
# (so Swagger shows the request body box for POST and PUT)
from drf_spectacular.utils import extend_schema

from .serializers import PatientSerializer, DoctorSerializer, AppointmentSerializer
from .models import Patient, Doctor, Appointment

# Create your views here.

# ======================================================================
# 1: FBV --> function based view (no rest framework)
# ======================================================================

#  (1) static data no models no restframework
def FBV(request):
    patients = [
        {
            'id': 1,
            'name': "ali",
            'age': 30,
            'gender': "Male",
            'phone': "010010001000"
        },
        {
            'id': 2,
            'name': "mona",
            'age': 25,
            'gender': "Female",
            'phone': "0121212121212"
        }
    ]
    return JsonResponse(patients, safe=False)


#  (2) data from models no restframework (ORM)
def get_all_patients(request):
    data = Patient.objects.all()
    response = {
        'patients': list(data.values())
    }

    return JsonResponse(response)


def get_all_doctors(request):
    data = Doctor.objects.all()
    response = {
        'doctors': list(data.values())
    }

    return JsonResponse(response)


# get by name (parameter included in the URL)
def get_patient_by_name(request, name):

    data = Patient.objects.filter(name=name)

    response = {
        'patient': list(data.values())
    }

    return JsonResponse(response)


# ======================================================================
# 2: FBV using rest framework (@api_view)
# ======================================================================

# get , post
@extend_schema(methods=['GET'], responses=PatientSerializer(many=True))
@extend_schema(methods=['POST'], request=PatientSerializer, responses={201: PatientSerializer})
@api_view(['GET', 'POST'])
def FBV_get_post_patient(request):

    # get
    if request.method == 'GET':
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    # post
    if request.method == 'POST':
        deserializer = PatientSerializer(data=request.data)
        if deserializer.is_valid():
            deserializer.save()
            return Response(deserializer.data, status=status.HTTP_201_CREATED)
        return Response(deserializer.errors, status=status.HTTP_400_BAD_REQUEST)


# get by pk , put , delete
@extend_schema(request=PatientSerializer, responses=PatientSerializer)
@api_view(['GET', 'PUT', 'DELETE'])
def FBV_getby_put_delete_patient(request, pk):

    try:
        patient = Patient.objects.get(pk=pk)
    except Patient.DoesNotExist:
        return Response(
            {'error': 'Patient not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == 'GET':
        serializer = PatientSerializer(patient)
        return Response(serializer.data)

    # PUT
    elif request.method == 'PUT':
        serializer = PatientSerializer(patient, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE (the patient and his appointments -> CASCADE)
    elif request.method == 'DELETE':
        patient.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ======================================================================
# 3: Viewsets
# ======================================================================

class DoctorViewSet(viewsets.ModelViewSet):

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

    # View-Level Configuration: only the admin can manage the doctors
    permission_classes = [IsAdminUser]


class AppointmentViewSet(viewsets.ModelViewSet):

    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

    # View-Level Configuration: only for this view
    authentication_classes = [BasicAuthentication, TokenAuthentication]
    permission_classes = [IsAuthenticated]


# ======================================================================
# Hospital APIs (FBV)
# ======================================================================

# 1- Book an appointment (patient with a doctor) using a FBV.
#    See the difference between FBV and viewsets.
@extend_schema(request=AppointmentSerializer, responses={201: AppointmentSerializer})
@api_view(['POST'])
def FBV_book_appointment(request):

    patient_id = request.data.get('patient')
    doctor_id = request.data.get('doctor')

    patient = get_object_or_404(Patient, pk=patient_id)
    doctor = get_object_or_404(Doctor, pk=doctor_id)

    deserializer = AppointmentSerializer(data=request.data)

    # is_valid() checks the date format and the UniqueConstraint
    # (a doctor cannot have two appointments at the same date and time)
    if deserializer.is_valid():
        # Every new appointment starts as Pending
        deserializer.save(status='Pending')

        return Response(
            deserializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        deserializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# 2- Schedule (confirm) an appointment: Pending -> Scheduled.
@extend_schema(request=None)
@api_view(['PUT'])
def schedule_appointment(request, pk):

    appointment = get_object_or_404(Appointment, pk=pk)

    if appointment.status != 'Pending':
        return Response(
            {'error': 'Appointment is not pending'},
            status=status.HTTP_400_BAD_REQUEST
        )

    appointment.status = 'Scheduled'
    appointment.save()

    return Response(
        {'message': 'Appointment scheduled successfully'},
        status=status.HTTP_200_OK
    )


# 3- Complete an appointment: Scheduled -> Completed.
@extend_schema(request=None)
@api_view(['PUT'])
def complete_appointment(request, pk):

    appointment = get_object_or_404(Appointment, pk=pk)

    if appointment.status != 'Scheduled':
        return Response(
            {'error': 'Appointment is not scheduled'},
            status=status.HTTP_400_BAD_REQUEST
        )

    appointment.status = 'Completed'
    appointment.save()

    return Response(
        {'message': 'Appointment completed successfully'},
        status=status.HTTP_200_OK
    )


# 4- List the patients of a specific doctor.
@extend_schema(responses=PatientSerializer(many=True))
@api_view(['GET'])
def doctor_patients(request, pk):

    doctor = get_object_or_404(Doctor, pk=pk)

    patients = Patient.objects.filter(
        appointments__doctor=doctor
    ).distinct()

    serializer = PatientSerializer(patients, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)


# 5- List the appointments that are still pending.
@extend_schema(responses=AppointmentSerializer(many=True))
@api_view(['GET'])
def pending_appointments(request):

    appointments = Appointment.objects.filter(status='Pending')

    serializer = AppointmentSerializer(appointments, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)
