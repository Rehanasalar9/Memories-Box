#!/usr/bin/env python3
"""
Memory Journal Database Seeding Script
Creates database with demo users and sample memories with generated images.
"""

import os
import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path

from werkzeug.security import generate_password_hash

# Sample memory data
SAMPLE_MEMORIES = [
    {
        "title": "Sunset at the Beach",
        "description": "A beautiful evening watching the sunset with friends. The sky painted in shades of orange and pink as waves gently crashed against the shore.",
        "days_ago": 30
    },
    {
        "title": "Mountain Hiking Adventure",
        "description": "Reached the summit after a challenging 3-hour hike. The view from the top was absolutely breathtaking - endless valleys and peaks stretching to the horizon.",
        "days_ago": 45
    },
    {
        "title": "Family Picnic in the Park",
        "description": "Spent a lovely afternoon with family in the local park. Kids played on the swings while we enjoyed homemade sandwiches and fresh lemonade under the old oak tree.",
        "days_ago": 60
    },
    {
        "title": "First Snow of Winter",
        "description": "Woke up to a magical winter wonderland. Everything was covered in a soft blanket of white snow. Built my first snowman of the season and had a snowball fight.",
        "days_ago": 90
    },
    {
        "title": "Concert Under the Stars",
        "description": "Attended an outdoor concert on a warm summer night. The music was incredible, and looking up at the stars between songs made it even more magical.",
        "days_ago": 120
    },
    {
        "title": "Graduation Day",
        "description": "One of the proudest moments of my life. Walking across that stage to receive my diploma, surrounded by family and friends cheering me on.",
        "days_ago": 180
    }
]

def create_svg_image(filename, color1, color2, width=400, height=300):
    """Create a simple gradient SVG image"""
    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:{color1};stop-opacity:1" />
      <stop offset="100%" style="stop-color:{color2};stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" fill="url(#grad1)" />
  <text x="50%" y="50%" font-family="Arial, sans-serif" font-size="24" 
        fill="white" text-anchor="middle" dominant-baseline="middle">
    Memory Image
  </text>
</svg>'''
    
    with open(filename, 'w') as f:
        f.write(svg_content)

def create_colored_square_image(filename, color, width=400, height=300):
    """Create a simple colored square PNG using basic Python"""
    # Simple PPM format for basic image creation
    ppm_header = f'P6\n{width} {height}\n255\n'
    
    # Convert hex color to RGB
    color = color.lstrip('#')
    rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    
    # Create pixel data
    pixel_data = rgb * (width * height)
    pixel_bytes = bytes(pixel_data)
    
    with open(filename, 'wb') as f:
        f.write(ppm_header.encode())
        f.write(pixel_bytes)

def seed_database():
    """Main function to seed the database"""
    print("Starting Memory Journal database seeding...")
    
    # Remove existing database
    if os.path.exists('database.db'):
        os.remove('database.db')
        print("Removed existing database.db")
    
    # Create database and tables
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            display_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            memory_date DATE NOT NULL,
            image_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create demo users
    demo_password_hash = generate_password_hash('DemoPass123')
    friend_password_hash = generate_password_hash('FriendPass123')
    
    cursor.execute(
        'INSERT INTO users (email, password_hash, display_name) VALUES (?, ?, ?)',
        ('demo@example.com', demo_password_hash, 'Demo User')
    )
    
    cursor.execute(
        'INSERT INTO users (email, password_hash, display_name) VALUES (?, ?, ?)',
        ('friend@example.com', friend_password_hash, 'Friend')
    )
    
    demo_user_id = cursor.lastrowid - 1  # Get demo user ID
    
    # Create images directory
    images_dir = Path('static/images')
    images_dir.mkdir(parents=True, exist_ok=True)
    
    # Sample colors for image generation
    colors = [
        ('#FF6B6B', '#4ECDC4'),  # Coral to Teal
        ('#45B7D1', '#96CEB4'),  # Blue to Green
        ('#F7DC6F', '#BB8FCE'),  # Yellow to Purple
        ('#FF8A80', '#82B1FF'),  # Pink to Blue
        ('#A5D6A7', '#FFAB91'),  # Green to Orange
        ('#CE93D8', '#FFF59D'),  # Purple to Yellow
    ]
    
    # Create memories for demo user
    for i, memory_data in enumerate(SAMPLE_MEMORIES):
        # Generate memory date
        memory_date = datetime.now() - timedelta(days=memory_data['days_ago'])
        memory_date_str = memory_date.strftime('%Y-%m-%d')
        
        # Create image
        color1, color2 = colors[i % len(colors)]
        image_filename = f"memory_{i+1}.svg"
        image_path = images_dir / image_filename
        
        create_svg_image(str(image_path), color1, color2)
        
        # Insert memory
        cursor.execute(
            'INSERT INTO memories (user_id, title, description, memory_date, image_path) VALUES (?, ?, ?, ?, ?)',
            (demo_user_id, memory_data['title'], memory_data['description'], 
             memory_date_str, image_filename)
        )
    
    # Commit all changes
    conn.commit()
    conn.close()
    
    print("Database seeding completed successfully!")
    print(f"Created 2 users (demo@example.com, friend@example.com)")
    print(f"Created {len(SAMPLE_MEMORIES)} sample memories with images")
    print(f"Images saved to: {images_dir}")
    print("\nDemo credentials:")
    print("Email: demo@example.com")
    print("Password: DemoPass123")

if __name__ == '__main__':
    seed_database()