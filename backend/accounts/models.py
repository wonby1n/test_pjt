# accounts/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    기획서의 '내 정보 조회' 및 '프로필 기능'을 반영한 커스텀 유저 모델
    """
    nickname = models.CharField(max_length=50, unique=True)
    profile_img = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(max_length=200, blank=True)
    
    # 소셜 기능: 팔로우 (Self-referencing ManyToMany)
    following = models.ManyToManyField(
        'self', 
        symmetrical=False, 
        related_name='followers', 
        blank=True
    )

    def __str__(self):
        return self.nickname