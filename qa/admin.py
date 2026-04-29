from django.contrib import admin
from .models import Question, Answer

# Question 모델 등록
admin.site.register(Question)

# Answer 모델 등록
admin.site.register(Answer)