"""Test suite for twitter_post_creation_utils module - parse_tweet function only."""
import os
import sys

# Setup paths
sys.path.insert(0, '/workspace/HERON/heron')
sys.path.insert(0, '/workspace/HERON/heron/bots/helpers/twitter_bot_utils')

from unittest.mock import Mock, patch
from django.conf import settings

# Configure minimal Django settings for testing
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='test-secret-key',
        INSTALLED_APPS=[],
        DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
        LINK_TOKEN="<<link>>",
        USER_TOKEN="<<user>>",
        TAG_TOKEN="<<tag>>",
    )

import django
django.setup()


# Import the parse_tweet function directly (pure Python, no Django models needed)
from twitter_post_creation_utils import parse_tweet


class TestParseTweet:
    """Tests for the parse_tweet function."""

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_normal_text(self, mock_logger):
        """Test parsing a normal tweet without special tokens."""
        text = "Hello world this is a test"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert template_text == "Hello world this is a test"
        assert links == []
        assert hashtags == []
        assert mentions == []
        # Cache logic: idx < num_words - 2 means we create caches for indices 0 to n-3
        # For "Hello world this is a test" (6 words), caches at indices 0,1,2,3 = 4 entries
        assert len(caches) == max(0, len(text.split()) - 2)

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_with_link(self, mock_logger):
        """Test parsing a tweet containing a URL."""
        text = "Check out http://example.com for more info"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert "http://example.com" in links
        assert "<<link>>" in template_text
        assert len(hashtags) == 0
        assert len(mentions) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_with_hashtag(self, mock_logger):
        """Test parsing a tweet containing a hashtag."""
        text = "Loving this #python programming"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert "python" in hashtags
        assert "<<link>>" in template_text  # Using LINK_TOKEN for hashtag per original code
        assert len(links) == 0
        assert len(mentions) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_with_mention(self, mock_logger):
        """Test parsing a tweet containing a mention."""
        text = "Hey @username how are you"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert "username" in mentions
        assert "<<user>>" in template_text  # Using USER_TOKEN for mention per original code
        assert len(links) == 0
        assert len(hashtags) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_retweet(self, mock_logger):
        """Test parsing a retweet."""
        text = "RT @originaluser: This is a retweet"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        # RT and username should be stripped
        assert template_text.startswith("This")
        assert len(hashtags) == 0
        assert len(mentions) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_empty(self, mock_logger):
        """Test parsing an empty tweet."""
        text = ""
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert template_text == ""
        assert len(caches) == 0
        assert len(hashtags) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_short(self, mock_logger):
        """Test parsing a very short tweet."""
        text = "Hi"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert template_text == "Hi"
        # No cache entries for tweets shorter than 4 words
        assert len(caches) == 0

    @patch('twitter_post_creation_utils.logger')
    def test_parse_tweet_multiple_special_tokens(self, mock_logger):
        """Test parsing a tweet with multiple special tokens."""
        text = "Check @user's link http://example.com #test"
        template_text, caches, template_caches, links, hashtags, mentions = parse_tweet(text)
        
        assert len(links) == 1
        assert len(hashtags) == 1
        assert len(mentions) == 1
        assert "<<link>>" in template_text
        assert "<<user>>" in template_text


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
