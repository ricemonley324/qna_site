from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # qa 앱 URL 연결
    path('', include('qa.urls')),

    # 로그인
    path('login/',
         auth_views.LoginView.as_view(template_name='qa/login.html'),
         name='login'),

    # 로그아웃
    path('logout/',
         auth_views.LogoutView.as_view(),
         name='logout'),
]