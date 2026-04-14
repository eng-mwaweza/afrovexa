from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('editor', 'Editor'),
        ('subscriber', 'Subscriber'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='subscriber')
    
    # Fix reverse accessor conflicts by adding related_name
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='accounts_user_set',  # Unique related_name
        blank=True,
        verbose_name='groups',
        help_text='The groups this user belongs to.',
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='accounts_user_set',  # Unique related_name
        blank=True,
        verbose_name='user permissions',
        help_text='Specific permissions for this user.',
    )
    
    def __str__(self):
        return self.username