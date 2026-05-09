import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from oauth2_provider.models import get_application_model


class Command(BaseCommand):
    help = "Create local OIDC clients for the OLT development stack."

    def handle(self, *args, **options):
        user = self._get_owner()
        self._ensure_clients(user)

    def _get_owner(self):
        email = os.environ["DJANGO_SUPERUSER_EMAIL"]
        User = get_user_model()
        return User.objects.get(email=email)

    def _ensure_clients(self, user):
        Application = get_application_model()
        clients = [
            {
                "name": "OLT Videos",
                "client_id": os.environ["PEERTUBE_OIDC_CLIENT_ID"],
                "client_secret": os.environ["PEERTUBE_OIDC_CLIENT_SECRET"],
                "redirect_uris": os.getenv(
                    "PEERTUBE_OIDC_REDIRECT_URIS",
                    "http://peertube.localhost/plugins/auth-openid-connect/router/code-cb",
                ),
            },
            {
                "name": "OLT AI Chat",
                "client_id": os.environ["LIBRECHAT_OIDC_CLIENT_ID"],
                "client_secret": os.environ["LIBRECHAT_OIDC_CLIENT_SECRET"],
                "redirect_uris": "http://chat.localhost/oauth/openid/callback",
            },
            {
                "name": "OLT Docs Proxy",
                "client_id": os.environ["CRYPTPAD_OAUTH_CLIENT_ID"],
                "client_secret": os.environ["CRYPTPAD_OAUTH_CLIENT_SECRET"],
                "redirect_uris": "\n".join(
                    [
                        "http://cryptpad.localhost/oauth2/callback",
                        "http://cryptpad.localhost/ssoauth",
                    ]
                ),
            },
            {
                "name": "OLT Flashcards Proxy",
                "client_id": os.environ["SCHOLARSOME_OAUTH_CLIENT_ID"],
                "client_secret": os.environ["SCHOLARSOME_OAUTH_CLIENT_SECRET"],
                "redirect_uris": "http://scholarsome.localhost/oauth2/callback",
            },
            {
                "name": "OLT Code Proxy",
                "client_id": os.environ["CODE_OAUTH_CLIENT_ID"],
                "client_secret": os.environ["CODE_OAUTH_CLIENT_SECRET"],
                "redirect_uris": "http://code.localhost/oauth2/callback",
            },
        ]

        for client in clients:
            app, created = Application.objects.update_or_create(
                client_id=client["client_id"],
                defaults={
                    "user": user,
                    "name": client["name"],
                    "client_secret": client["client_secret"],
                    "client_type": "confidential",
                    "authorization_grant_type": "authorization-code",
                    "redirect_uris": client["redirect_uris"],
                    "algorithm": "RS256",
                    "skip_authorization": True,
                },
            )
            status = "created" if created else "updated"
            self.stdout.write(self.style.SUCCESS(f"OIDC client {status}: {app.name}"))
