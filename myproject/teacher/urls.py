from django.urls import path,include
from .import views
from rest_framework.routers import DefaultRouter
from.api_views import TeacherViewSet

router = DefaultRouter()
router.register(r'teachers', TeacherViewSet)
urlpatterns = [
    path('',views.teacher),
    path('edit/ <int:id>',views.edit_teacher, name = 'edit_teacher'),
    path('delete/ <int:id>',views.delete_teacher, name = 'delete_teacher'),
    path('search/', views.search_teacher, name = 'search_teacher'),
    path('api/',include(router.urls)),
]
