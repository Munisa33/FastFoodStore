from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout,authenticate
from django.views import generic
from admin_panel.services import get_table,get_categories,get_users,get_products,get_order_by_user,get_order,get_order_product
from django.urls import reverse_lazy
from app_for_users.models import *

from .form import CategoryForm, UserForm, ProductForm, OrderForm


def login_required_deco(func):
    return login_required(func,login_url='login_page')

@login_required_deco
def logout_page(request):
    logout(request)
    return redirect("login_page")


def login_page(request):
    if request.POST:
        username=request.POST.get('username')
        password=request.POST.get("password")
        user=authenticate(request,password=password,username=username)

        if user is not None:
            login(request, user)
            return redirect('home_page')

    return render(request,'login.html')


@login_required_deco
def home_page(request):
  categories=Category.objects.all()
  products=Product.objects.all()
  users=User.objects.all()
  orders=Order.objects.all()
  categories_product=[]
  table_list=get_table()
  print("bu table dan kelgan ma'lumot:",table_list)

  for category in categories:
      categories_product.append(
          {
              'category':category.name,
              'product':len(Product.objects.filter(category_id=category.id))
          }
      )

  ctx = {
        'counts': {
            'categories': len(categories),
            'users': len(users),
            'products': len(products),
            'orders':len(orders),

        },
        'category_product':categories_product,
        'table_list':table_list,
    }
  return render(request,'index.html',ctx)

class SignUpView(generic.CreateView):
    form_class=UserCreationForm
    success_url=reverse_lazy('login_page')
    template_name='signup.html'



@login_required_deco
def category_create(request):
    model=Category()
    form=CategoryForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created category: {request.POST.get('name')}"]
        request.session["actions"] = actions

        category_count = request.session.get('category_count', 0)
        category_count += 1
        request.session["category_count"] = category_count

        return redirect('category_list')
    ctx={
        'model':model,
        'form': form
    }
    return render(request,'category/form.html',ctx)

@login_required_deco
def category_edit(request,pk):
    model=Category.objects.get(pk=pk)
    form=CategoryForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()

        actions = request.session.get('actions', [])
        actions += [f"You edited Category: {request.POST.get('name')}"]
        request.session["actions"] = actions

        return redirect('category_list')
    ctx={
        'model':model,
        'form': form

    }
    return render(request,'category/form.html',ctx)


@login_required_deco
def category_delete(request,pk):
    model=Category.objects.get(pk=pk)
    model.delete()
    return redirect('category_list')


@login_required_deco
def category_list(request):
    categories=get_categories()
    print(categories)
    ctx={
        'categories':categories
    }
    return render(request,'category/list.html',ctx)


# _______-User____


@login_required_deco
def user_list(request):
    users=get_users()
    print(users)
    ctx={
        'users':users
    }
    return render(request,'user/list.html',ctx)


@login_required_deco
def user_create(request):
    model=User()
    form=UserForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        print('Form valid: ')
        form.save()
        actions = request.session.get('actions', [])
        actions += [f"You created user: {request.POST.get('first_name')}"]
        request.session["actions"] = actions

        category_count = request.session.get('user_count', 0)
        category_count += 1
        request.session["user_count"] = category_count

        return redirect('user_list')
    else:
        print('form xatolik:', form.errors)
    ctx={
        'model':model,
        'form': form
    }
    return render(request,'user/form.html',ctx)

@login_required_deco
def user_edit(request,pk):
    model=User.objects.get(pk=pk)
    form=UserForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()

        actions = request.session.get('actions', [])
        actions += [f"You edited user: {request.POST.get('name')}"]
        request.session["actions"] = actions

        return redirect('user_list')
    ctx={
        'model':model,
        'form': form

    }
    return render(request,'user/form.html',ctx)


@login_required_deco
def user_delete(request,pk):
    model=User.objects.get(pk=pk)
    model.delete()
    return redirect('user_list')

# ________Product__________

@login_required_deco
def product_list(request):
    products=get_products()
    print(products)
    ctx={
        'products':products
    }
    return render(request,'product/list.html',ctx)


@login_required_deco
def product_create(request):
    model=Product()
    form=ProductForm(request.POST , request.FILES , instance=model)
    if request.POST and form.is_valid():
        print('Form valid: ')
        form.save()

        actions = request.session.get('actions', [])
        actions += [f"You created product: {request.POST.get('name')}"]
        request.session["actions"] = actions

        product_count = request.session.get('product_count', 0)
        product_count += 1
        request.session["product_count"] = product_count



        return redirect('product_list')
    else:
        print('form errer: ',form.errors)
    ctx={
        "model": model,
        'form': form
    }
    return render(request,'product/form.html',ctx)



@login_required_deco
def product_edit(request,pk):
    model=Product.objects.get(pk=pk)
    form=ProductForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()

        actions = request.session.get('actions', [])
        actions += [f"You edited product: {request.POST.get('name')}"]
        request.session["actions"] = actions

        return redirect('product_list')
    ctx={
        'model':model,
        'form': form
    }
    return render(request,'product/form.html',ctx)


@login_required_deco
def product_delete(request,pk):
    model=Product.objects.get(pk=pk)
    model.delete()
    return redirect('product_list')


@login_required_deco
def order_list(request):
    orders=get_order
    print(orders)
    ctx={
        'orders':orders
    }
    return render(request,'order/list.html',ctx)


@login_required_deco
def user_order_list(request,id):
    user_order=get_order_by_user(id=id)
    print(user_order)
    ctx = {
        'user_order': user_order
    }
    return render(request, 'user_order/list.html', ctx)


@login_required_deco
def orderproduct_list(request,id):
    productorders =get_order_product(id=id)
    ctx = {
        'productorders': productorders
    }
    return render(request, "productorder/list.html", ctx)
