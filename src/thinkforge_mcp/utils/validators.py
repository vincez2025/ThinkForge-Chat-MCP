"""Input validation utilities."""

import re
from typing import Any

from .errors import MCPError


class ValidationError(MCPError):
    """Validation error."""
    
    def __init__(self, message: str):
        super().__init__("VALIDATION_ERROR", message)


class Validator:
    """Input validators."""
    
    @staticmethod
    def conversation_id(value: str) -> str:
        """Validate conversation ID format."""
        if not isinstance(value, str):
            raise ValidationError("Conversation ID must be a string")
        
        if not re.match(r'^[a-f0-9-]{36}$', value):
            raise ValidationError("Invalid conversation ID format")
        
        return value
    
    @staticmethod
    def tag(value: str) -> str:
        """Validate and normalize tag."""
        if not isinstance(value, str):
            raise ValidationError("Tag must be a string")
        
        normalized = value.lower().strip()
        
        if not re.match(r'^[a-z0-9-]+$', normalized):
            raise ValidationError(
                "Tags must be lowercase alphanumeric with hyphens only"
            )
        
        if len(normalized) < 2:
            raise ValidationError("Tag must be at least 2 characters")
        
        if len(normalized) > 50:
            raise ValidationError("Tag must be 50 characters or less")
        
        return normalized
    
    @staticmethod
    def folder_name(value: str) -> str:
        """Validate folder name."""
        if not isinstance(value, str):
            raise ValidationError("Folder name must be a string")
        
        if len(value.strip()) < 1:
            raise ValidationError("Folder name cannot be empty")
        
        if len(value) > 100:
            raise ValidationError("Folder name must be 100 characters or less")
        
        return value.strip()
    
    @staticmethod
    def project_id(value: str) -> str:
        """Validate project ID format."""
        if not isinstance(value, str):
            raise ValidationError("Project ID must be a string")
        
        if not re.match(r'^[a-f0-9-]{36}$', value):
            raise ValidationError("Invalid project ID format")
        
        return value
