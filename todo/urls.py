from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('delete/<int:todo_id>/', views.delete_todo, name="delete_todo"),
    path('update/<int:todo_id>/', views.update_todo, name="update_todo"),
    path('complete/<int:todo_id>/', views.complete_todo, name="complete_todo"),
    path('uncomplete/<int:todo_id>/', views.uncomplete_todo, name="uncomplete_todo"),
    path('signup/', views.signup, name="signup"),
    path('login/', views.custom_login, name='login'),   
    path("logout/", views.custon_logout, name="logout"),
]
