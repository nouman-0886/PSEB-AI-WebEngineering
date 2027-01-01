from .models import Shop


def shop_status(request):
    return {'shop_exists': Shop.objects.exists()}
