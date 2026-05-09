from oauth2_provider.oauth2_validators import OAuth2Validator


class OLTOAuth2Validator(OAuth2Validator):
    oidc_claim_scope = OAuth2Validator.oidc_claim_scope.copy()

    def get_additional_claims(self):
        return {
            "preferred_username": lambda request: request.user.email,
            "email": lambda request: request.user.email,
            "email_verified": lambda request: True,
            "name": lambda request: request.user.get_full_name() or request.user.email,
            "given_name": lambda request: request.user.first_name,
            "family_name": lambda request: request.user.last_name,
        }

    def get_userinfo_claims(self, request):
        claims = super().get_userinfo_claims(request)
        user = request.user
        claims.update(
            {
                "preferred_username": user.email,
                "email": user.email,
                "email_verified": True,
                "name": user.get_full_name() or user.email,
                "given_name": user.first_name,
                "family_name": user.last_name,
            }
        )
        return claims

