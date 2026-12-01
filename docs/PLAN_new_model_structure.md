# New Model Structure for HERON Discord Botnet

## Task
Create new Django models for the modernized HERON project that supports:
- Twitter data intake (scraped, stored indefinitely)
- Discord output (bot responses posted to Discord)
- 1:1 conversations between bots
- Simple JSON-based personality/state profiles
- Local LLM integration

## Files

### Change:
- `heron/bots/models/base.py` - Replace legacy abstract models with concrete new models

### Create:
- None initially (new models will be in base.py or separate files)

## Tests
Run Django migrations and verify model creation:
```bash
cd /workspace/HERON && python manage.py makemigrations bots
python manage.py migrate
```

## Acceptance Criteria
- [ ] `Bot` model stores core identity (username, display name, avatar URL, personality JSON)
- [ ] `TwitterMessage` model stores scraped Twitter data (content, author, created_at, tweet_id, hashtags, mentions, links)
- [ ] `DiscordMessage` model stores bot responses posted to Discord (content, author, posted_at, channel_id, guild_id)
- [ ] `Conversation` model tracks 1:1 conversations between two bots with indefinite history
- [ ] Personality stored as JSON field in Bot model (traits, preferences, emotional state)
- [ ] Models use platform-specific naming to differentiate data sources clearly
- [ ] No Watson/NLP models removed from schema
- [ ] Models support proactive bot initiation (timestamp-based triggers)

## Steps

### Phase 1: Bot Model ✅ COMPLETED
- [x] Step 01: Define `Bot` model with fields: username (unique), display_name, avatar_url, personality (JSONField)
- [x] Step 02: Add methods for personality access/update (get_personality(), update_personality())
- [x] Step 03: Ensure Bot can be queried by username and has unique constraint

### Phase 2: Platform-Specific Message Models ✅ COMPLETED
- [x] Step 04: Define `TwitterMessage` model with fields: content, author (FK→Bot), tweet_id (unique), created_at, hashtags (JSON array), mentions (JSON array), links (JSON array)
- [x] Step 05: Define `DiscordMessage` model with fields: content, author (FK→Bot), posted_at, channel_id, guild_id
- [x] Step 06: Add indexes on author and created_at for efficient conversation history queries

### Phase 3: Conversation Model ✅ COMPLETED
- [x] Step 07: Define `Conversation` model with fields: bot1 (FK to Bot), bot2 (FK to Bot), created_at
- [x] Step 08: Add unique constraint ensuring (bot1, bot2) and (bot2, bot1) are treated as same conversation
- [x] Step 09: Create `ConversationMessage` model linking Conversation + Message with index position

### Phase 4: Integration & Testing ⏳ PENDING
- [ ] Step 10: Run makemigrations and migrate to create tables (requires Django upgrade for JSONField support)
- [ ] Step 11: Write Django shell test script to verify model relationships work correctly (create bot, post twitter message, generate discord response)
- [ ] Step 12: Update existing scraper code to save to `TwitterMessage` instead of old TwitterPost model

## Notes on Implementation
- Models created in `/workspace/HERON/heron/bots/models/base.py`
- Legacy abstract models (Word, Sentence, MarkovChain, SentenceCache) removed
- New concrete models use Django's JSONField (requires Django 3.1+)
- Current project uses Django 1.11.6 - will need upgrade for migrations to work

## Assumptions
- Using Django's built-in JSONField (available in Django 3.1+)
- Bot usernames are unique across the system
- Conversations are always 1:1 between two bots (no group conversations)
- Personality JSON structure will be defined separately but stored as-is in database
- Twitter scraping stores to `TwitterMessage` model, bot responses stored to `DiscordMessage` model
- Each platform has its own message model with platform-specific fields

## Blockers
- **Django version upgrade required**: Current project uses Django 1.11.6, but JSONField was added in Django 3.1+
- **Action needed**: Upgrade Django to 3.2+ (LTS) before running migrations
- **Migration path**: May need to use `django-jsonfield-backport` package for intermediate upgrade

## Notes on Platform-Specific Models
- Twitter messages are read-only (scraped data, never modified)
- Discord messages are write-once (bot responses posted to Discord)
- Both message types link back to the same `Bot` author for conversation tracking
- Conversation history will contain mixed TwitterMessage and DiscordMessage objects
