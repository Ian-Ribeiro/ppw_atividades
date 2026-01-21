"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import include, path
from rest_framework import routers

from app import views

router = routers.DefaultRouter()
router.register(r"users", views.UserViewSet)
router.register(r"groups", views.GroupViewSet)
router.register(r"livros", views.LivroViewSet)
router.register(r"autores", views.AutorViewSet)
router.register(r"editoras", views.EditoraViewSet)

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.

from app.views import index
urlpatterns = [
    # Rotas HTML primeiro
    path('', views.index, name='index'),                # página inicial: /
    path('index/', views.index, name='index-page'),     # alternativa: /index/
    path('livros/', views.livros_view, name='livros'),  # página livros: /livros/
    path('autores/', views.autores_view, name='autores'), # página autores: /autores/
    path('editoras/', views.editoras_view, name='editoras'), # página editoras: /editoras/

    # Rotas da API com prefixo /api/
    path('api/', include(router.urls)),

    # Login da API
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
]

