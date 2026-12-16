from django.shortcuts import render, redirect
from django.contrib import messages
from django import forms
from django.utils import timezone
from rest_framework import viewsets
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer
from rest_framework.permissions import IsAuthenticated




def home(request):
    return render(request, 'index.html')


class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


# ---- Frontend pages ----

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'no_of_guests', 'bookingdate']
        widgets = {
            'bookingdate': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_no_of_guests(self):
        guests = self.cleaned_data['no_of_guests']
        if guests < 1:
            raise forms.ValidationError('Number of guests must be at least 1.')
        return guests

    def clean_bookingdate(self):
        date = self.cleaned_data['bookingdate']
        if date < timezone.localdate():
            raise forms.ValidationError('The booking date cannot be in the past.')
        return date


def about(request):
    return render(request, 'about.html')


def menu(request):
    items = Menu.objects.all()
    return render(request, 'menu.html', {'items': items})


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your table has been booked. Thank you!')
            return redirect('booking')
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})
