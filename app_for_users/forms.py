
from django import forms
from .models import *

class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields="__all__"


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields= "__all__"



class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields="__all__"



class OrderForm(forms.ModelForm):
    class Meta:
        model=Order
        fields='__all__'

    def save(self, commit=True,*args,**kwargs):
        model=super().save(commit=False)
        model.costumer=kwargs.get('costumer',None)
        if commit:
            model.save()
        return model


class OrderProductForm(forms.ModelForm):
    class Meta:
        model=Order_item
        fields="__all__"