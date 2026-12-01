from django.db import models
import json
from django.utils import timezone


class Bot(models.Model):
    """
    Core bot identity model with personality/profile storage.
    Used across all platforms (Twitter, Discord).
    """
    username = models.CharField(max_length=255, unique=True)
    display_name = models.CharField(max_length=255, default="")
    avatar_url = models.URLField(blank=True, null=True)
    personality = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Bots"

    def __str__(self):
        return f"{self.username} ({self.display_name})"

    def get_personality(self) -> dict:
        """Get the bot's personality profile."""
        return self.personality or {}

    def update_personality(self, updates: dict) -> None:
        """Update specific fields in the personality profile."""
        if not self.personality:
            self.personality = {}
        self.personality.update(updates)
        self.save()


class TwitterMessage(models.Model):
    """
    Scraped Twitter messages (read-only source data).
    Stores original tweets for conversation history and LLM context.
    """
    content = models.TextField()
    author = models.ForeignKey(Bot, on_delete=models.CASCADE, related_name='twitter_messages')
    tweet_id = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(db_index=True)
    hashtags = models.JSONField(default=list)
    mentions = models.JSONField(default=list)
    links = models.JSONField(default=list)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['author', '-created_at']),
        ]

    def __str__(self):
        return f"Tweet {self.tweet_id[:8]} by {self.author.username}"


class DiscordMessage(models.Model):
    """
    Bot responses posted to Discord (write-once output).
    Stores messages the bot has generated and posted.
    """
    content = models.TextField()
    author = models.ForeignKey(Bot, on_delete=models.CASCADE, related_name='discord_messages')
    posted_at = models.DateTimeField(db_index=True)
    channel_id = models.CharField(max_length=100)
    guild_id = models.CharField(max_length=100)

    class Meta:
        ordering = ['-posted_at']
        indexes = [
            models.Index(fields=['author', '-posted_at']),
        ]

    def __str__(self):
        return f"Discord message by {self.author.username}"


class Conversation(models.Model):
    """
    1:1 conversation between two bots.
    Tracks conversation history indefinitely with mixed Twitter and Discord messages.
    """
    bot1 = models.ForeignKey(Bot, on_delete=models.CASCADE, related_name='conversations_as_bot1')
    bot2 = models.ForeignKey(Bot, on_delete=models.CASCADE, related_name='conversations_as_bot2')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['bot1', 'bot2'],
                name='unique_conversation_bot1_bot2'
            ),
            models.UniqueConstraint(
                fields=['bot2', 'bot1'],
                name='unique_conversation_bot2_bot1'
            ),
        ]

    def __str__(self):
        return f"Conversation: {self.bot1.username} ↔ {self.bot2.username}"

    @classmethod
    def get_or_create(cls, bot1, bot2):
        """Get existing conversation or create new one (handles bidirectional lookup)."""
        try:
            return cls.objects.get(bot1=bot1, bot2=bot2)
        except cls.DoesNotExist:
            try:
                return cls.objects.get(bot1=bot2, bot2=bot1)
            except cls.DoesNotExist:
                return cls.objects.create(bot1=bot1, bot2=bot2)


class ConversationMessage(models.Model):
    """
    Links messages to conversations with index position.
    Stores both TwitterMessages and DiscordMessages in conversation order.
    """
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='conversation_messages')
    message_type = models.CharField(max_length=20)  # 'twitter' or 'discord'
    twitter_message = models.ForeignKey(TwitterMessage, on_delete=models.SET_NULL, null=True, blank=True)
    discord_message = models.ForeignKey(DiscordMessage, on_delete=models.SET_NULL, null=True, blank=True)
    index = models.IntegerField(db_index=True)

    class Meta:
        ordering=['index']
        constraints = [
            models.UniqueConstraint(
                fields=['conversation', 'index'],
                name='unique_message_index_per_conversation'
            ),
        ]

    def __str__(self):
        if self.twitter_message:
            return f"Conv {self.conversation.id} msg {self.index}: Twitter"
        elif self.discord_message:
            return f"Conv {self.conversation.id} msg {self.index}: Discord"
        return f"Conv {self.conversation.id} msg {self.index}"

    @property
    def message(self):
        """Get the actual message object (Twitter or Discord)."""
        return self.twitter_message or self.discord_message
