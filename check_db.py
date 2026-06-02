import sys
import os

# Add the application directory to the path so we can import the models
sys.path.append('C:\\mc0245_v2')

from app import app, db, User, Post, Comment, Message

with app.app_context():
    print(f"Total Users: {User.query.count()}")
    print(f"Total Posts: {Post.query.count()}")
    print(f"Total Comments: {Comment.query.count()}")
    print(f"Total Messages: {Message.query.count()}")
    
    print("\n--- Flagged Status ---")
    print(f"Flagged Posts: {Post.query.filter_by(is_flagged=True).count()}")
    print(f"Flagged Comments: {Comment.query.filter_by(is_flagged=True).count()}")
    print(f"Flagged Messages: {Message.query.filter_by(is_flagged=True).count()}")
    
    # Check if there are any posts where is_flagged is True but the query didn't catch it for some reason
    all_posts = Post.query.all()
    flagged_in_list = [p for p in all_posts if p.is_flagged]
    print(f"\nFlagged Posts (manual check): {len(flagged_in_list)}")
    
    # Sample names of people who flagged something
    if flagged_in_list:
        print(f"Sample flagged post authors: {[p.author.username for p in flagged_in_list[:5]]}")
