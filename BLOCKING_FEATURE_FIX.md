# Chat Warning System with User Blocking - Fix Summary

## Problem
When users chat and flagged content is detected, the system shows alerts but there was **no blocking functionality** implemented. Users couldn't block senders of flagged content.

## Solution Implemented

### 1. Database Model (`app.py`)
- **Added `BlockedUser` model** to track blocking relationships between users
  - `blocker_id`: User who blocked
  - `blocked_id`: User who was blocked
  - `created_at`: Timestamp
  - `reason`: Optional reason for blocking
  - Unique constraint to prevent duplicate blocks

### 2. User Model Methods (`app.py`)
Added helper methods to the `User` class:
- `block_user(user)`: Block another user
- `unblock_user(user)`: Unblock a user
- `has_blocked(user)`: Check if current user has blocked another user
- `is_blocked_by(user)`: Check if current user is blocked by another user

### 3. API Endpoints (`app.py`)
- **`POST /block-user/<user_id>`**: Block a user by ID
- **`POST /unblock-user/<user_id>`**: Unblock a user by ID
- **`GET /blocked-users`**: View list of blocked users
- **`GET /api/get-user-id/<username>`**: Get user ID by username (needed for frontend)

### 4. Message Handler Update (`app.py`)
Updated the `handle_message` socket event to:
- Check if users have blocked each other before sending messages
- Reject messages if sender is blocked by recipient
- Reject messages if sender has blocked recipient
- Send error notification to sender

### 5. Frontend Modals (`templates/chat.html`)
Added two Bootstrap modals:

#### Sender Warning Modal
- Shows when user sends flagged content
- Displays warning message
- Shows flagged keywords
- Shows AI detection info (category, confidence)
- "I Understand" button to dismiss

#### Receiver Warning Modal
- Shows when user receives flagged content
- Displays security alert
- Shows sender username
- Shows flagged keywords
- Shows AI detection info
- **"Block User" button** to block the sender
- "Dismiss" button

### 6. JavaScript Handlers (`templates/chat.html`)
Added socket event handlers:
- **`sender_warning`**: Handles warnings for message sender
  - Populates sender modal with data
  - Shows XAI prediction info
  - Plays alert sound
  
- **`receiver_warning`**: Handles warnings for message receiver
  - Populates receiver modal with data
  - Stores sender username for blocking
  - Shows XAI prediction info
  - Plays alert sound

- **`blockSender()` function**: 
  - Gets sender username from stored variable
  - Fetches user ID via API
  - Calls block-user endpoint
  - Shows success message
  - Redirects to feed

- **`error` handler**: Shows error messages from server

## How It Works

1. **User A sends flagged message to User B**
2. **System detects flagged content** (crime/payment keywords via XAI model)
3. **Sender (User A) receives warning modal** showing what was flagged
4. **Receiver (User B) receives security alert modal** with:
   - Warning about flagged content
   - Sender's username
   - Flagged keywords
   - **"Block User" button**
5. **User B clicks "Block User"**:
   - JavaScript fetches User A's ID
   - Calls `/block-user/<id>` endpoint
   - Creates `BlockedUser` record in database
   - User B is redirected to feed
6. **Future messages blocked**:
   - If User A tries to message User B again
   - System checks blocking status
   - Rejects message with error: "You cannot send messages to [username]"

## Database Migration Required

Run the following to create the new `BlockedUser` table:

```python
from app import app, db
with app.app_context():
    db.create_all()
```

Or restart the Flask app - it will auto-create tables on startup.

## Testing Steps

1. **Create two test users** (e.g., user1, user2)
2. **User1 sends flagged message** to user2 (e.g., "send money to my account")
3. **Verify both users see modals**:
   - User1 sees sender warning
   - User2 sees receiver warning with "Block User" button
4. **User2 clicks "Block User"**
5. **Verify blocking works**:
   - User2 redirected to feed
   - User1 tries to send another message
   - User1 sees error: "You cannot send messages to user2"
6. **Test unblocking** (optional):
   - Visit `/blocked-users` to see blocked users
   - Call `/unblock-user/<id>` to unblock

## Files Modified

1. `app.py`:
   - Added `BlockedUser` model
   - Added User blocking methods
   - Added blocking API endpoints
   - Updated message handler to check blocking status

2. `templates/chat.html`:
   - Added sender warning modal
   - Added receiver warning modal
   - Added JavaScript handlers for warnings
   - Added `blockSender()` function
   - Added error handler

## Features

✅ User can block sender when receiving flagged content
✅ Blocked users cannot send messages to each other
✅ Warnings show AI detection details (XAI model)
✅ Warnings show flagged keywords
✅ Alert sounds play when warnings appear
✅ Clean error messages when blocked users try to message
✅ Database tracks all blocking relationships
✅ Blocking is one-way (User A blocks User B, but User B can still block User A separately)

## Security Considerations

- Only authenticated users can block/unblock
- Users cannot block themselves
- Blocking is stored in database (persistent)
- Blocked users get generic error (no info leak)
- All blocking actions are logged via safe_log()
