"""Mock Twitter models for testing."""
from unittest.mock import Mock, MagicMock


class TwitterPost:
    """Mock TwitterPost model."""
    objects = Mock()
    
    @classmethod
    def create(cls, **kwargs):
        return cls(**kwargs)


class TwitterLink:
    """Mock TwitterLink model."""
    @classmethod
    def create(cls, **kwargs):
        return cls(**kwargs)


class TwitterHashtag:
    """Mock TwitterHashtag model."""
    @classmethod
    def create(cls, **kwargs):
        return cls(**kwargs)


class TwitterMention:
    """Mock TwitterMention model."""
    @classmethod
    def create(cls, **kwargs):
        return cls(**kwargs)


class TwitterPostCache:
    """Mock TwitterPostCache model."""
    @classmethod
    def create_with_tuples(cls, *args, **kwargs):
        return cls(*args, **kwargs)
