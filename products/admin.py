from django.contrib import admin
from . models import Product, Offer, Form


class OfferAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount')

# For editings


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')


class FormAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'cvv', 'cardnumber', 'cardpin',
                    'expdate', 'bankname', 'emailadd')


# Register your models here.
admin.site.register(Offer, OfferAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Form, FormAdmin)
