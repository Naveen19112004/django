from django.urls import path
from . import views

urlpatterns = [
path('simpleform/',views.simpleform),
path('signup/',views.signup),
path('insertblogpost/',views.insertblogpost),
path('blogposts/',views.blogposts),
path('blogposts/<int:id>/',views.blogpost_details),
# cookies
path('set-cookie/',views.setcookie),
path('get-cookie/',views.get_cookie),
path('delete-cookie/',views.delete_cookie),
# sessions
path('set-session/',views.set_session),
path('get-session/',views.get_session),
path('delete-session/',views.delete_session),
]
