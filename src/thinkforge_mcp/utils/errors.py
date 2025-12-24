"""Error definitions."""


class MCPError(Exception):
    """Base MCP error."""
    
    def __init__(self, code: str, message: str, details: dict = None):
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(message)


class ChromeBridgeError(MCPError):
    """Chrome bridge communication error."""
    
    def __init__(self, message: str):
        super().__init__("CHROME_BRIDGE_ERROR", message)


class SubscriptionRequiredError(MCPError):
    """Subscription required for premium feature."""
    
    def __init__(self, feature_name: str):
        super().__init__(
            "SUBSCRIPTION_REQUIRED",
            f"{feature_name} requires Think Forge Premium",
            {
                "feature": feature_name,
                "upgradeUrl": "https://thinkforge.app/upgrade",
                "benefits": [
                    "AI-powered organization",
                    "Advanced analytics",
                    "Unlimited projects"
                ]
            }
        )
