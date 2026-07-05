from django import forms
from .models import Order

PRODUCT_QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 21)]

class CartAddProductForm(forms.Form):
    quantity = forms.TypedChoiceField(
        choices=PRODUCT_QUANTITY_CHOICES,
        coerce=int,
        label="Количество",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )


class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Имя', 'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Фамилия', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}),
            'address': forms.TextInput(attrs={'placeholder': 'Адрес доставки', 'class': 'form-input'}),
            'postal_code': forms.TextInput(attrs={'placeholder': 'Почтовый индекс', 'class': 'form-input'}),
            'city': forms.TextInput(attrs={'placeholder': 'Город', 'class': 'form-input'}),
        }
