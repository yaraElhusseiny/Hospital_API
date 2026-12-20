from rest_framework import serializers
from .models import Patient, Doctor, Appointment


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        # 'appointments' is the related name -> bring the patient and his appointments
        fields = ['pk', 'name', 'age', 'gender', 'phone_number', 'email', 'appointments']
        # appointments are created through the booking API, not from the patient form
        read_only_fields = ['appointments']

    # The patient must enter a phone number or an email
    def validate(self, data):
        # an empty value is saved as null (so unique works)
        if not data.get('phone_number'):
            data['phone_number'] = None
        if not data.get('email'):
            data['email'] = None

        if data['phone_number'] is None and data['email'] is None:
            raise serializers.ValidationError('Please enter a phone number or an email')
        return data


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    # Show the patient name with the doctor name
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'patient_name', 'doctor', 'doctor_name', 'appointment_date', 'status']
