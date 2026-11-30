# HERON Modernization: Deletion Plan

## Goal
Remove all obsolete code from the HERON project before building a Discord-based modern version. This is a cleanup phase, not implementation.

---

## Resource Files (To Be Deleted)

### 1. Twitter Scraping Infrastructure (~350 lines)
**Files:**
- `heron/bots/helpers/twitter_api_interface.py`
- `heron/bots/helpers/twitter_getters.py`
- `heron/bots/models/twitter.py` (entire file - Twitter-specific models)

**Why:** HERON's core data source was Twitter. Discord has its own API and doesn't need Tweepy/mechanize scraping or Twitter-specific models.

---

### 2. IBM Watson NLP Integration (~250 lines)
**Files:**
- `heron/bots/helpers/watson_utils.py`
- `heron/bots/helpers/nlp_utils.py`

**Why:** IBM Watson Tone Analyzer and Natural Language Understanding APIs are dated (version 2017). Modern LLMs handle sentiment/emotion internally via prompts. This entire stack is obsolete.

---

### 3. Django Infrastructure (~400 lines)
**Files:**
- `heron/manage.py` - Django management script
- `heron/runserver.sh` - Django dev server launcher
- `heron/daily_jobs.py` - Scheduled Twitter scraping jobs
- `heron/tone_tester.py` - Watson API tests

**Why:** Moving to a simple Python Discord bot, not a full Django web app. These files won't be used.

---

### 4. discord.py Library Copy (~200 lines) ⚠️ CRITICAL
**Directory:**
- `discord.py/` (entire directory)

**Why:** This is the **official open-source discord.py library source code**, NOT your project's code. It can be installed via `pip install discord.py`. Keep it deleted to avoid confusion.

---

### 5. Django Migrations (~2KB total, 20+ files)
**Directory:**
- `heron/bots/migrations/` (entire directory)
- Any `local_settings.py.example` or template files

**Why:** New architecture needs a fresh SQLite schema. Old migrations are for Twitter/Django models that won't exist anymore.

---

### 6. Outdated Documentation & Deployment (~150 lines)
**Files:**
- `docs/Main Api Flow.graffle` - Mac-only diagram format, obsolete
- `resources.md` - Research links to deprecated APIs (Twitter, Watson)
- `start_gunicorn.sh` - Gunicorn WSGI launcher (Django production)
- `daily_jobs.sh` - Cron job for Twitter scraping

**Why:** References to services that won't be used. Deployment scripts are for a web app you're not building.

---

### 7. Old Test Suite (~100 lines)
**Files:**
- `heron/bots/tests.py` - Django test suite (won't work with new architecture)

**Why:** Tests are tied to old models and APIs. Will rewrite tests for Discord bot.

---

## What to KEEP (Modernize, Don't Delete)

### Core Concepts Worth Preserving:
1. **Model ideas** (`heron/bots/models/base.py`)
   - Keep: Bot profiles, Post/Message models, Conversation tracking
   - Rename: `TwitterBot` → `DiscordBot`, `TwitterPost` → `Message`

2. **Conversation logic** (`heron/bots/helpers/twitter_bot_utils/conversation_utils.py`)
   - Keep: Speaker rotation, conversation history management
   - Remove: Twitter-specific parts only

3. **Text generation structure** (`heron/bots/helpers/twitter_bot_utils/text_generation_utils.py`)
   - Replace: Markov chains with LLM calls
   - Keep: How responses are generated and cached

4. **Emotion-based bot profiles** (`heron/bots/helpers/twitter_bot_utils/emotion_utils.py`)
   - Keep: Concept of emotion-specific bots (joy_bot, anger_bot)
   - Replace: Watson API with LLM system prompts

---

## Deletion Summary

| Category | Files to Delete | Lines Removed | Priority |
|----------|-----------------|---------------|----------|
| discord.py library copy | 1 directory | ~200 lines | **Critical** (Not your code) |
| Twitter scraping | 3 files | ~350 lines | High |
| Watson NLP | 2 files | ~250 lines | High |
| Django infrastructure | 4 files | ~400 lines | Medium |
| Migrations | 1 directory (20+ files) | ~2KB total | Low |
| Old docs/deploy | 4 files | ~150 lines | Low |
| Tests | 1 file | ~100 lines | Medium |

**Total: ~1,450 lines of obsolete code to delete (~60-70% of codebase)**

---

## Acceptance Criteria

After deletion:
- [ ] No references to Twitter API, Tweepy, or mechanize remain
- [ ] No IBM Watson API calls or dependencies exist
- [ ] No Django management scripts or settings files remain
- [ ] `discord.py/` directory is completely removed
- [ ] Only core concepts (Bot models, Conversation logic, Emotion profiles) remain for modernization

---

## Implementation Steps

- [x] Step 01 — Review entire codebase and identify obsolete files
- [x] Step 02 — Create backup of project (git commit or copy)
- [x] Step 03 — Delete `discord.py/` directory (critical first step)
- [x] Step 04 — Delete Twitter scraping modules (`helpers/twitter_*`, `models/twitter.py`)
- [x] Step 05 — Delete Watson NLP integration (`watson_utils.py`, `nlp_utils.py`)
- [x] Step 06 — Delete Django infrastructure files (`manage.py`, `runserver.sh`, `daily_jobs.py`, `tone_tester.py`)
- [x] Step 07 — Delete migrations directory and template settings
- [x] Step 08 — Delete outdated docs/deployment scripts
- [x] Step 09 — Delete old test suite
- [ ] Step 10 — Verify remaining code is clean and ready for Discord bot implementation

---

## Notes

- This deletion plan assumes you have git version control. If not, create a full backup before deleting anything.
- The files to KEEP should be reviewed for modernization (renaming, simplifying) but not deleted entirely.
- After deletion, the project will be ~30% of its original size and ready for Discord bot implementation.
