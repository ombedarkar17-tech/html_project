from django.test import TestCase
from django.urls import reverse

from .models import GymMember


class GymMemberModelTest(TestCase):
    def test_member_fields(self):
        member = GymMember.objects.create(
            name='Alex Morgan',
            age=30,
            city='Springfield',
            membership_type='Cardio',
        )

        self.assertEqual(member.name, 'Alex Morgan')
        self.assertEqual(member.age, 30)
        self.assertEqual(member.city, 'Springfield')
        self.assertEqual(member.membership_type, 'Cardio')

    def test_membership_type_choices(self):
        self.assertEqual(
            GymMember._meta.get_field('membership_type').choices,
            GymMember.MEMBERSHIP_CHOICES,
        )


class GymMemberViewsTest(TestCase):
    def test_create_form_renders_membership_dropdown(self):
        response = self.client.get(reverse('member_create'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<select', html=False)
        self.assertContains(response, 'Personal Trainer')
        self.assertContains(response, 'Without Personal Trainer')
        self.assertContains(response, 'Cardio')

    def test_member_api_creates_member(self):
        response = self.client.post(
            '/members/api/members/',
            {
                'name': 'Taylor Lee',
                'age': 28,
                'city': 'Riverside',
                'membership_type': 'Personal Trainer',
            },
            content_type='application/json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            GymMember.objects.get().membership_type,
            'Personal Trainer',
        )
