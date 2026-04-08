from django import forms
from .models import Booking, FlightLeg, TravelRequest
from django.forms import inlineformset_factory

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['trip_type', 'journey_type', 'passengers_adults', 'passengers_children', 'passengers_infants', 'travel_class']

class FlightLegForm(forms.ModelForm):
    class Meta:
        model = FlightLeg
        fields = ['departure', 'destination', 'departure_date', 'return_date']
        widgets = {
            'departure_date': forms.DateInput(attrs={'type': 'date'}),
            'return_date': forms.DateInput(attrs={'type': 'date'}),
        }

FlightLegFormSet = inlineformset_factory(Booking, FlightLeg, form=FlightLegForm, extra=1, can_delete=True)

class TravelRequestForm(forms.ModelForm):
    class Meta:
        model = TravelRequest
        fields = ['destination', 'depart_date', 'return_date', 'duration']
        widgets = {
            'depart_date': forms.DateInput(attrs={'type': 'date'}),
            'return_date': forms.DateInput(attrs={'type': 'date'}),
        }