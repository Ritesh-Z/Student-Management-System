from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """Configuration for the accounts app.
    
    Handles user authentication, profiles, role management,
    and teacher CRUD operations.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
