from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post
class PostModelTest(TestCase):
        def test_str_representation(self):
            user = User.objects.create_user(username='testuser', password='password')
            post = Post.objects.create(author=user, content='This is a test post that is very long.')
            str_output = str(post)
            print(str_output)
            self.assertEqual(str_output, 'testuser:This is a test post ')
