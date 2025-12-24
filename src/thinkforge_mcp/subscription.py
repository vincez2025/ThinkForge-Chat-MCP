"""Subscription validation and tier management."""

import logging
from datetime import datetime, timedelta
from typing import Optional

import httpx

logger = logging.getLogger(__name__)


class SubscriptionManager:
    """Manages subscription validation and caching."""
    
    def __init__(self):
        self._cache: dict[str, tuple[str, datetime]] = {}
        self._cache_duration = timedelta(minutes=5)
        self.api_base_url = "https://api.thinkforge.app/v1"
    
    async def get_tier(self, user_id: str, auth_token: str) -> str:
        """Get user's subscription tier with caching."""
        # Check cache first
        if user_id in self._cache:
            tier, expires = self._cache[user_id]
            if datetime.now() < expires:
                logger.debug(f"Cache hit for user {user_id}: {tier}")
                return tier
        
        # Cache miss or expired - validate with API
        tier = await self._validate_with_api(user_id, auth_token)
        
        # Cache result
        self._cache[user_id] = (tier, datetime.now() + self._cache_duration)
        
        return tier
    
    async def _validate_with_api(self, user_id: str, auth_token: str) -> str:
        """Validate subscription with Think Forge API."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.api_base_url}/mcp/validate",
                    json={"userId": user_id},
                    headers={"Authorization": f"Bearer {auth_token}"},
                    timeout=5.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    has_subscription = data.get("hasActiveSubscription", False)
                    tier = "premium" if has_subscription else "free"
                    logger.info(f"User {user_id} validated as {tier}")
                    return tier
                else:
                    logger.warning(
                        f"Subscription validation failed: {response.status_code}"
                    )
                    return "free"
        
        except Exception as e:
            logger.error(f"Error validating subscription: {e}")
            # Fail open for better UX (or fail closed for security)
            return "free"
    
    def invalidate_cache(self, user_id: str) -> None:
        """Invalidate cached tier for user."""
        self._cache.pop(user_id, None)
        logger.debug(f"Cache invalidated for user {user_id}")
