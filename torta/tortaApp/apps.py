from django.apps import AppConfig


class CakeShopAppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "tortaApp"

    def ready(self):
        from . import signals
