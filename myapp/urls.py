from django.urls import path,include
from myapp import views
from myapp.views import ShiftViewSet, MethodViewSet, MachineViewSet, ManViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'shifts', ShiftViewSet)
router.register(r'methods', MethodViewSet)
router.register(r'machines', MachineViewSet)
router.register(r'men', ManViewSet)
urlpatterns = [
    path('home', views.home, name='home'),
    path('create_method/', views.create_method, name='create_method'),
    path('methods/', views.method_list, name='method_list'),
    path('login/', views.login, name='login'),
    path('man_list/', views.man_list, name='man_list'),
    path('man_create/', views.man_create, name='man_create'),
    path('man_update<int:id>/', views.man_update, name='man_update'),
    path('man_delete<int:id>/', views.man_delete, name='man_delete'),

path('materials/', views.material_list, name='material_list'),
    path('materials/create/', views.material_create, name='material_create'),
    path('materials/update/<int:id>/', views.material_update, name='material_update'),
    path('materials/delete/<int:id>/', views.material_delete, name='material_delete'),




    path('machines/', views.machine_list, name='machine_list'),
    path('machines/create/',views. machine_create, name='machine_create'),
    path('machines/<int:id>/',views. machine_update, name='machine_update'),
    path('machines/<int:id>/delete/',views.machine_delete, name='machine_delete'),

    path('methods/', views.method_list, name='method_list'),
    path('methods/create/', views.method_create, name='method_create'),
    path('methods/update/<int:id>/', views.method_update, name='method_update'),
    path('methods/delete/<int:id>/', views.method_delete, name='method_delete'),


    path('shifts/', views.shift_list, name='shift_list'),
    path('shifts/create/', views.shift_create, name='shift_create'),
    path('shifts/update/<int:id>/', views.shift_update, name='shift_update'),
    path('shifts/delete/<int:id>/', views.shift_delete, name='shift_delete'),
    path('api/', include(router.urls)),
]