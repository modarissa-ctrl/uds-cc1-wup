from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Question, Choice, UserVote


class RegistrationTest(TestCase):
    def test_register_new_user(self):
        """New user can register and is redirected to polls index."""
        response = self.client.post(reverse('polls:register'), {
            'email': 'testuser@test.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertRedirects(response, reverse('polls:index'))
        self.assertTrue(User.objects.filter(username='testuser@test.com').exists())

    def test_register_logs_user_in(self):
        """After registration user is automatically logged in."""
        self.client.post(reverse('polls:register'), {
            'email': 'testuser@test.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        response = self.client.get(reverse('polls:index'))
        self.assertTrue(response.context['user'].is_authenticated)


class LoginTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test@test.com',
            password='StrongPass123!'
        )

    def test_login_valid_user(self):
        """Valid credentials log the user in."""
        response = self.client.post(reverse('login'), {
            'username': 'test@test.com',
            'password': 'StrongPass123!',
        })
        self.assertRedirects(response, reverse('polls:index'))

    def test_unauthenticated_vote_redirects_to_login(self):
        """Anonymous users are redirected to login when trying to vote."""
        question = Question.objects.create(
            question_text='Test question?',
            pub_date=timezone.now()
        )
        response = self.client.get(
            reverse('polls:vote', args=(question.id,))
        )
        self.assertRedirects(
            response,
            f'/accounts/login/?next=/polls/{question.id}/vote/'
        )


class VotingTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='voter@test.com',
            password='StrongPass123!'
        )
        self.client.login(
            username='voter@test.com',
            password='StrongPass123!'
        )
        self.question = Question.objects.create(
            question_text='Favourite language?',
            pub_date=timezone.now()
        )
        self.choice = Choice.objects.create(
            question=self.question,
            choice_text='Python',
            votes=0
        )

    def test_vote_creates_uservote_record(self):
        """Casting a vote creates a UserVote record."""
        self.client.post(
            reverse('polls:vote', args=(self.question.id,)),
            {'choice': self.choice.id}
        )
        self.assertTrue(
            UserVote.objects.filter(
                user=self.user,
                question=self.question
            ).exists()
        )

    def test_vote_increments_choice_votes(self):
        """Casting a vote increments the choice vote counter."""
        self.client.post(
            reverse('polls:vote', args=(self.question.id,)),
            {'choice': self.choice.id}
        )
        self.choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 1)

    def test_double_vote_prevented(self):
        """Second vote attempt shows error message."""
        self.client.post(
            reverse('polls:vote', args=(self.question.id,)),
            {'choice': self.choice.id}
        )
        response = self.client.post(
            reverse('polls:vote', args=(self.question.id,)),
            {'choice': self.choice.id}
        )
        self.assertContains(response, 'already voted')


class MyVotesTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='voter@test.com',
            password='StrongPass123!'
        )
        self.other_user = User.objects.create_user(
            username='other@test.com',
            password='StrongPass123!'
        )
        self.client.login(
            username='voter@test.com',
            password='StrongPass123!'
        )
        self.question = Question.objects.create(
            question_text='Favourite language?',
            pub_date=timezone.now()
        )
        self.choice = Choice.objects.create(
            question=self.question,
            choice_text='Python',
            votes=0
        )

    def test_my_votes_shows_own_votes(self):
        """My Votes page shows the logged-in user's votes."""
        UserVote.objects.create(
            user=self.user,
            question=self.question,
            choice=self.choice
        )
        response = self.client.get(reverse('polls:my_votes'))
        self.assertContains(response, 'Favourite language?')

    def test_my_votes_hides_other_users_votes(self):
        """My Votes page does not show other users' votes."""
        UserVote.objects.create(
            user=self.other_user,
            question=self.question,
            choice=self.choice
        )
        response = self.client.get(reverse('polls:my_votes'))
        self.assertNotContains(response, 'Favourite language?')

    def test_my_votes_requires_login(self):
        """Anonymous users are redirected to login."""
        self.client.logout()
        response = self.client.get(reverse('polls:my_votes'))
        self.assertRedirects(
            response,
            '/accounts/login/?next=/polls/my-votes/'
        )