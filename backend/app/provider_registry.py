"""Central provider registry. Only the no-cost demo provider is enabled."""
from .providers import AIProvider, DemoProvider

class ProviderConfigurationError(ValueError):
    pass

def create_provider(name: str, real_providers_enabled: bool = False) -> AIProvider:
    normalized = name.strip().lower()
    if normalized == "demo":
        return DemoProvider()
    if not real_providers_enabled:
        raise ProviderConfigurationError(
            "Real AI providers are disabled until cost and data safeguards are approved."
        )
    raise ProviderConfigurationError(
        f"Provider '{normalized}' is not implemented or approved."
    )
