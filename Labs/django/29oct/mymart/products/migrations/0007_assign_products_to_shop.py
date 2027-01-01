from django.db import migrations


def assign_products(apps, schema_editor):
    Shop = apps.get_model('products', 'Shop')
    Products = apps.get_model('products', 'Products')
    # Ek hi shop ho to bina shop walay products usay de do
    if Shop.objects.count() == 1:
        Products.objects.filter(shop__isnull=True).update(shop=Shop.objects.get())


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0006_alter_products_shop'),
    ]

    operations = [
        migrations.RunPython(assign_products, migrations.RunPython.noop),
    ]
