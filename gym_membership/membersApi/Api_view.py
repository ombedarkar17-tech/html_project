from rest_framework import viewsets

from .Serializer import GymMemberSerializer
from .models import GymMember


class GymMemberViewSet(viewsets.ModelViewSet):
    queryset = GymMember.objects.all()
    serializer_class = GymMemberSerializer
