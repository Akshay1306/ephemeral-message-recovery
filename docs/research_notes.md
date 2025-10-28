# Research Notes

## WhatsApp Database Structure

**Location:** `/data/data/com.whatsapp/databases/msgstore.db`

**Key Tables:**
- `messages` - All messages
- `message_media` - Photos/videos
- `chat` - Conversation metadata

**When "View Once" is used:**
- Message is marked with `media_wa_type = 7`
- After viewing, `media_size` set to 0
- But file path remains in `message_media_path` column!

**Discovery:** The thumbnail is cached separately in:
`/data/data/com.whatsapp/cache/` with format `view_once_[id].jpg`

### Test Results (Oct 27)
- Created test View Once message
- Viewed it (should be "deleted")
- Found thumbnail still in cache for ~2 hours
- Database still has file path reference

**This is recoverable!**

---

## Signal Database Structure

**Location:** `/data/data/org.thoughtcrime.securesms/databases/signal.db`

**Encryption:** Uses SQLCipher (encrypted SQLite)
- Need to find encryption key first
- Key might be in shared preferences

**Disappearing Messages:**
- Column `expires_in` shows timer (30s, 1m, 1h, etc)
- Column `expire_started` shows when countdown began
- Message text in `body` column

**Issue:** Database is encrypted. Need to:
1. Extract key from device
2. Decrypt database
3. Then parse normally

**Note to self:** Focus on WhatsApp first (unencrypted), add Signal later

---

## Snapchat (Initial Research)

**Location:** `/data/data/com.snapchat.android/`

**Cache structure:**
```
cache/
  stories_cache/
  received_image_snaps/
  my_snaps/
```

**Finding:** Snapchat stores thumbnails in cache even after "deletion"
File names are random UUIDs, need to parse JSON metadata

**TODO:** Need to understand Snapchat's file naming convention

---

## SQLite Freelist Pages

**Learning:** When SQLite deletes a row, it doesn't erase it immediately. The page is marked as "free" and added to a freelist.

**Structure:**
```
SQLite file = multiple pages (usually 4KB each)
Deleted data stays in freelist pages until overwritten
```

**Tools checked:**
- sqlite3 command line - can't see freelist
- DB Browser for SQLite - same issue
- Need custom parser to read raw bytes

**This is why my tool is needed!**

---

## Questions I Still Have

1. How long do WAL files persist?
2. What about iPhone backups vs Android backups?
3. How to handle app updates that change database schema?
4. Legal considerations for different countries?

---

## Useful Resources

- SQLite file format docs: https://www.sqlite.org/fileformat.html
- Android data locations: /data/data/[package_name]/
- iOS: Need jailbreak or backup extraction

**Updated:** October 28, 2024