from django.db import models
from django.contrib.auth.models import User


class Question(models.Model):
    # 제목
    title = models.CharField(max_length=200)

    # 내용
    content = models.TextField()

    # 작성자
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # 작성일
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Answer(models.Model):
    # 질문 참조
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')

    # 내용
    content = models.TextField()

    # 작성자
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # 작성일
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Answer to {self.question.title} by {self.author.username}"