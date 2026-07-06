from django.contrib.auth.models import User
from django.test import TestCase

from posts.models import Follow
from .models import Profile


class ProfileTests(TestCase):
    def test_profile_created_for_new_user(self):
        user = User.objects.create_user(username='demo', password='secret123')
        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_follow_toggle_updates_counts(self):
        follower = User.objects.create_user(username='follower', password='secret123')
        followed = User.objects.create_user(username='followed', password='secret123')

        Follow.objects.create(follower=follower, followed=followed)
        follower.profile.update_counts()
        followed.profile.update_counts()

        self.assertEqual(follower.profile.following_count, 1)
        self.assertEqual(followed.profile.followers_count, 1)

        Follow.objects.filter(follower=follower, followed=followed).delete()
        follower.profile.update_counts()
        followed.profile.update_counts()

        self.assertEqual(follower.profile.following_count, 0)
        self.assertEqual(followed.profile.followers_count, 0)
