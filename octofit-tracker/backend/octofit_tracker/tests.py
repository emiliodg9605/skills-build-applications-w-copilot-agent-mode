# Basic tests for all endpoints
from django.test import TestCase
from rest_framework.test import APIClient
from .models import User, Team, Activity, Leaderboard, Workout

class APITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_api_root(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_users(self):
        response = self.client.get('/users/')
        self.assertIn(response.status_code, [200, 301, 302])

    def test_teams(self):
        response = self.client.get('/teams/')
        self.assertIn(response.status_code, [200, 301, 302])

    def test_activities(self):
        response = self.client.get('/activities/')
        self.assertIn(response.status_code, [200, 301, 302])

    def test_leaderboard(self):
        response = self.client.get('/leaderboard/')
        self.assertIn(response.status_code, [200, 301, 302])

    def test_workouts(self):
        response = self.client.get('/workouts/')
        self.assertIn(response.status_code, [200, 301, 302])
