import sys
import os

# Add the application directory to the path so we can import the models
sys.path.append('C:\\mc0245_v2')

from app import app, db, User, Post, Comment, Message

with app.app_context():
    posts = Post.query.all()
    print(f"Post Analysis ({len(posts)} total):")
    for p in posts:
        print(f"  ID: {p.id}, Flagged: {p.is_flagged}, Keywords: {p.flagged_keywords}, Caption: '{p.caption}'")
    
    comments = Comment.query.all()
    print(f"\nComment Analysis ({len(comments)} total):")
    for c in comments:
        print(f"  ID: {c.id}, Flagged: {c.is_flagged}, Keywords: {c.flagged_keywords}, Content: '{c.content}'")
