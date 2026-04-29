from django.urls import path
from . import views

urlpatterns = [
    # 질문 목록
    path('', views.question_list, name='question_list'),

    # 질문 상세
    path('question/<int:pk>/', views.question_detail, name='question_detail'),

    # 질문 작성
    path('ask/', views.ask_question, name='ask_question'),
]