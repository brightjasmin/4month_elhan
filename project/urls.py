from django.urls import path, include
urlpatterns=[path('', include('posts.urls')), path('user/', include('user.urls'))]