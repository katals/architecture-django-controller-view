from django.shortcuts import render, redirect
from django.views import View
from django import forms 
from django.views.generic import TemplateView

# Clase de productos y vistas relacionadas
class ProductForm(forms.Form):
    name = forms.CharField(required=True)
    price = forms.FloatField(required=True)
    
class ProductCreateView(View):
    template_name = 'products/create.html'
    def get(self, request):
        form = ProductForm()
        viewData = {}
        viewData["title"] = "Create product"
        viewData["form"] = form
        return render(request, self.template_name, viewData)

    def post(self, request):
        form = ProductForm(request.POST)
        if form.is_valid():
            return redirect(form)
        else: 
            viewData = {}
            viewData["title"] = "Create product"
            viewData["form"] = form
            return render(request, self.template_name, viewData)

class Product:
    products = [
        {"id": "1", "name": "TV", "description": "Best TV", "price": 1000.00},
        {"id": "2", "name": "iPhone", "description": "Best iPhone", "price": 1200.00},
        {"id": "3", "name": "Chromecast", "description": "Best Chromecast", "price": 50.00},
        {"id": "4", "name": "Glasses", "description": "Best Glasses", "price": 200.00},
    ]

class ProductIndexView(View):
    template_name = 'products/index.html'

    def get(self, request):
        viewData = {
            "title": "Products - Online Store",
            "subtitle": "List of products",
            "products": Product.products,
        }
        return render(request, self.template_name, viewData)

class ProductShowView(View):
    template_name = 'products/show.html'

    def get(self, request, id):
        product = Product.products[int(id) - 1]
        viewData = {
            "title": f"{product['name']} - Online Store",
            "subtitle": f"{product['name']} - Product information",
            "product": product,
            "description": product['description'],
            "price": product['price'],
        }
        return render(request, self.template_name, viewData)

# Vista basada en clase para la página principal
class HomePageView(TemplateView):
    template_name = 'pages/home.html'


# Vista basada en clase para la página "About"
class AboutPageView(TemplateView):
    template_name = 'pages/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "About us - Online Store",
            "subtitle": "About us",
            "description": "This is an about page ...",
            "author": "Developed by: Juan Muñoz",
        })
        return context
