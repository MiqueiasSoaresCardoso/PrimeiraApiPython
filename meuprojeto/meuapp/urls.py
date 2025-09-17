import path
from rest_framework.routers import DefaultRouter
from django.urls import include, path
from .views import TarefaViewSet

#isso aqui configura automaticamente as Urls para as suas Viewa
router = DefaultRouter()
router.register(r'tarefas', TarefaViewSet)

urlpatterns = [
    path('',include(router.urls))
]