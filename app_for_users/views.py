import json
from itertools import product

from django.http import JsonResponse
from django.shortcuts import render, redirect

from config.settings import MEDIA_ROOT
from .forms import OrderForm, UserForm
from .models import *
from .services import get_product_by_id,get_user_by_phone



def home_page(request):
    if request.Get:
        product=get_product_by_id(request.Get.get('product_id',0))
        return JsonResponse(product)


def order_page(request):
    if request.GET:
        user=get_user_by_phone(request.GET.get('phone_number',0))
        return JsonResponse(user)


def index(request):
    categories=Category.objects.all()
    products=Product.objects.all()
    orders=[]
    order_list=request.COOKIES.get('orders')
    total_price=0
    print(order_list)
    print(total_price)
    if order_list:
        for key, val in json.loads(order_list).items():
            try:
                product=Product.objects.get(pk=int(key))
                orders.append({
                    "product": Product.objects.get(pk=int(key)),
                    "count": val
                })
                total_price+=product.price*val
            except Product.DoesNotExist:
                pass
    ctx={
        'categories':categories,
        'products':products,
        'orders':orders,
        'total_price':total_price,
        'MEDIA_ROOT':MEDIA_ROOT
    }

    response=render(request,'food/index.html',ctx)
    response.set_cookie("greeting",'hello')
    return response


def main_order(request):
    model = User()
    if request.POST:
        try:
            model = User.objects.get(phone_number=request.POST.get('phone-number', ''))
        except:
            model = User()
        form = UserForm(request.POST or None, instance=model)
        if form.is_valid():
            user = form.save()
            formOrder = OrderForm(request.POST or None, instance=Order())
            if formOrder.is_valid():
                order = formOrder.save(user=user)
                print('order: ', order)
                order_list = request.COOKIES.get('orders')

                for key,value in json.loads(order_list).items():
                    product=get_product_by_id(int(key))

                    counts=value
                    order_product=Order_item(
                        count=counts,
                        price=product['price'],
                        product_id=product['id'],
                        order_id=order.id
                    )
                    order_product.save()

                return redirect('index')
            else:
                print(formOrder.errors)
        else:
            print(form.errors)

    categories=Category.objects.all()
    products=Product.objects.all()
    orders=[]
    order_list=request.COOKIES.get('orders')
    total_price=request.COOKIES.get('total_price',0)
    print(order_list)
    print(total_price)
    if order_list:
        for key, val in json.loads(order_list).items():
            orders.append(
                {
                    "product":Product.objects.get(pk=int(key)),
                    "count":val
                }
            )
    ctx={
        'categories':categories,
        'products':products,
        'orders':orders,
        'total_price':total_price,
        'MEDIA_ROOT':MEDIA_ROOT
    }

    response=render(request,'food/index.html',ctx)
    response.set_cookie("greeting",'hello')
    return response