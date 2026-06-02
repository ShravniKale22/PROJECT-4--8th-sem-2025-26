import sys
import os

# Add the application directory to the path so we can import the models
sys.path.append('C:\\mc0245_v2')

from app import app, db, User, Post, Comment, Message

with app.app_context():
    # Find a user to act as author
    user = User.query.first()
    if not user:
        print("No users found!")
        sys.exit(1)
        
    print(f"Using user: {user.username}")
    
    # Try to create a flagged post
    # Note: image_filename must exist in uploads/posts for it to be visible, but we just want to see if it saves.
    p = Post(
        caption="I want to murder someone", # 'murder' is a crime keyword
        image_filename="test.jpg",
        user_id=user.id,
        is_flagged=True,
        flagged_keywords="murder"
    )
    db.session.add(p)
    
    # Try to create a flagged comment
    c = Comment(
        content="This is a fraud link", # 'fraud' is a crime keyword
        user_id=user.id,
        post_id=p.id if p.id else 1, # p.id might be None until commit or flush
        is_flagged=True,
        flagged_keywords="fraud"
    )
    # We need a real post_id if possible, or we'll flush
    db.session.flush()
    c.post_id = p.id
    db.session.add(c)
    
    db.session.commit()
    print("Created 1 flagged post and 1 flagged comment manually.")
    
    print(f"\n--- Flagged Status (After) ---")
    print(f"Flagged Posts: {Post.query.filter_by(is_flagged=True).count()}")
    print(f"Flagged Comments: {Comment.query.filter_by(is_flagged=True).count()}")
