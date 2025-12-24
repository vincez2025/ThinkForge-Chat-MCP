"""Utility functions for tools."""

from typing import Any


class SubscriptionRequiredError(Exception):
    """Raised when a premium feature is accessed without subscription."""
    
    def __init__(self, feature_name: str):
        self.feature_name = feature_name
        self.message = f"{feature_name} requires Think Forge Premium"
        self.details = {
            "feature": feature_name,
            "upgradeUrl": "https://thinkforge.app/upgrade",
            "benefits": [
                "AI-powered organization",
                "Advanced analytics",
                "Unlimited projects"
            ]
        }
        super().__init__(self.message)
