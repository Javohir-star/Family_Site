from rest_framework.serializers import ModelSerializer

from apps.users.models import Person

class PersonSerializer(ModelSerializer):
    class Meta:
        model = Person
        fields = ['id', 'full_name', 'birth_date', 'gender', 'parent']
        read_only_fields = ['id']

