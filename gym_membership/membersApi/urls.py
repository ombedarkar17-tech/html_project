from django.urls import path
from rest_framework.routers import DefaultRouter

from .Api_view import GymMemberViewSet
from .views import (
    MemberCreateView,
    MemberDeleteView,
    MemberListView,
    MemberUpdateView,
)

router = DefaultRouter()
router.register('api/members', GymMemberViewSet, basename='gymmember')

urlpatterns = [
    path('', MemberListView.as_view(), name='member_list'),
    path('add/', MemberCreateView.as_view(), name='member_create'),
    path('edit/<int:pk>/', MemberUpdateView.as_view(), name='member_update'),
    path('delete/<int:pk>/', MemberDeleteView.as_view(), name='member_delete'),
]

urlpatterns += router.urls
