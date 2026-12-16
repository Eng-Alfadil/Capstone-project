from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home, about, menu, booking, MenuViewSet, BookingViewSet

router = DefaultRouter()

router.register('menu', MenuViewSet)
router.register('booking', BookingViewSet)


urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('menu/', menu, name='menu'),
    path('booking/', booking, name='booking'),
    path('api/', include(router.urls)),

]
