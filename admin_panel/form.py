from itertools import product

from django import forms
from app_for_users.models import *

class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields="__all__"
        widgets={
            'name':forms.TelInput(attrs={'class':"form-control"})
        }


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields= "__all__"
        exclude=['created_at']
        widgets = {
        "first_name":forms.TextInput(attrs={'class':'form-control'}),
        "last_name":forms.TextInput(attrs={'class':'form-control'}),
        "phone_number":forms.TextInput(attrs={'class':'form-control'}),
        "address":forms.TextInput(attrs={'class':'form-control'}),
        "created_at":forms.DateInput(attrs={'class':'form-control'}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields="__all__"
        widgets={
            'image': forms.FileInput(attrs={'class': 'form-control',
                                            'onchange':'loadFile(event)'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control'}),
            'cost': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['costumer', 'address', 'status', 'payment_type',]
        widgets = {
            'costumer':forms.Select(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 4, 'cols': 15}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'payment_type': forms.Select(attrs={'class': 'form-control'}),
        }


# class Order_itmForm(forms.ModelForm):
#     class Meta:
#         model=Order_itm
#         fields=['product', 'count', 'total']
#         widgets={
#             'product':forms.Select(attrs={'class':'form-control'}),
#
#         }