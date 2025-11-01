import os
import sqlite3
from datetime import datetime
from functools import wraps
from pathlib import Path

from flask import (Flask, render_template, request, redirect, url_for, 
                   session, flash, jsonify, send_from_directory)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)
# Use environment variable for secret key in production, fallback to default for development
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')

# Configuration
UPLOAD_FOLDER = 'static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'svg'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Database setup
def get_db():
    db = sqlite3.connect('database.db')
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with app.app_context():
        db = get_db()
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                display_name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        db.execute('''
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
        db.commit()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Utility functions
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_user_by_id(user_id):
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    db.close()
    return user

def get_current_user():
    if 'user_id' in session:
        return get_user_by_id(session['user_id'])
    return None

# Routes
@app.route('/')
def home():
    user = get_current_user()
    memories = []
    
    if user:
        db = get_db()
        memories = db.execute(
            'SELECT * FROM memories WHERE user_id = ? ORDER BY memory_date DESC LIMIT 6',
            (user['id'],)
        ).fetchall()
        db.close()
    
    return render_template('home.html', user=user, memories=memories)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['password']
        display_name = request.form['display_name'].strip()
        
        # Validation
        if not email or not password or not display_name:
            flash('All fields are required.')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.')
            return render_template('register.html')
        
        # Check if user exists
        db = get_db()
        existing_user = db.execute('SELECT id FROM users WHERE email = ?', (email,)).fetchone()
        
        if existing_user:
            flash('Email already registered. Please use a different email or log in.')
            db.close()
            return render_template('register.html')
        
        # Create user
        password_hash = generate_password_hash(password)
        db.execute(
            'INSERT INTO users (email, password_hash, display_name) VALUES (?, ?, ?)',
            (email, password_hash, display_name)
        )
        db.commit()
        
        # Auto-login
        user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        db.close()
        
        session['user_id'] = user['id']
        session['just_registered'] = True
        
        return redirect(url_for('home'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password = request.form['password']
        
        if not email or not password:
            flash('Email and password are required.')
            return render_template('login.html')
        
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        db.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password.')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.')
    return redirect(url_for('home'))

@app.route('/memories')
@login_required
def memories():
    db = get_db()
    memories = db.execute(
        'SELECT * FROM memories WHERE user_id = ? ORDER BY memory_date DESC',
        (session['user_id'],)
    ).fetchall()
    db.close()
    
    return render_template('memories.html', memories=memories)

@app.route('/memories/new', methods=['GET', 'POST'])
@login_required
def new_memory():
    if request.method == 'POST':
        title = request.form['title'].strip()
        description = request.form['description'].strip()
        memory_date = request.form['memory_date']
        
        if not title or not description or not memory_date:
            flash('Title, description, and date are required.')
            return render_template('new_memory.html')
        
        image_path = None
        
        # Handle file upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                
                # Ensure upload directory exists
                upload_path = Path(app.config['UPLOAD_FOLDER'])
                upload_path.mkdir(exist_ok=True)
                
                file.save(upload_path / filename)
                image_path = filename
        
        # Save to database
        db = get_db()
        db.execute(
            'INSERT INTO memories (user_id, title, description, memory_date, image_path) VALUES (?, ?, ?, ?, ?)',
            (session['user_id'], title, description, memory_date, image_path)
        )
        db.commit()
        db.close()
        
        flash('Memory created successfully!')
        return redirect(url_for('memories'))
    
    return render_template('new_memory.html')

@app.route('/memories/<int:memory_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_memory(memory_id):
    db = get_db()
    memory = db.execute(
        'SELECT * FROM memories WHERE id = ? AND user_id = ?',
        (memory_id, session['user_id'])
    ).fetchone()
    
    if not memory:
        db.close()
        flash('Memory not found.')
        return redirect(url_for('memories'))
    
    if request.method == 'POST':
        title = request.form['title'].strip()
        description = request.form['description'].strip()
        memory_date = request.form['memory_date']
        
        if not title or not description or not memory_date:
            flash('Title, description, and date are required.')
            return render_template('edit_memory.html', memory=memory)
        
        # Handle file upload
        image_path = memory['image_path']
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                # Delete old image if exists
                if memory['image_path']:
                    old_image_path = Path(app.config['UPLOAD_FOLDER']) / memory['image_path']
                    if old_image_path.exists():
                        old_image_path.unlink()
                
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                
                upload_path = Path(app.config['UPLOAD_FOLDER'])
                upload_path.mkdir(exist_ok=True)
                
                file.save(upload_path / filename)
                image_path = filename
        
        # Update database
        db.execute(
            'UPDATE memories SET title = ?, description = ?, memory_date = ?, image_path = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
            (title, description, memory_date, image_path, memory_id)
        )
        db.commit()
        db.close()
        
        flash('Memory updated successfully!')
        return redirect(url_for('memories'))
    
    db.close()
    return render_template('edit_memory.html', memory=memory)

@app.route('/memories/<int:memory_id>/delete', methods=['POST'])
@login_required
def delete_memory(memory_id):
    db = get_db()
    memory = db.execute(
        'SELECT * FROM memories WHERE id = ? AND user_id = ?',
        (memory_id, session['user_id'])
    ).fetchone()
    
    if not memory:
        db.close()
        return jsonify({'success': False, 'message': 'Memory not found.'})
    
    # Delete image if exists
    if memory['image_path']:
        image_path = Path(app.config['UPLOAD_FOLDER']) / memory['image_path']
        if image_path.exists():
            image_path.unlink()
    
    # Delete from database
    db.execute('DELETE FROM memories WHERE id = ?', (memory_id,))
    db.commit()
    db.close()
    
    return jsonify({'success': True, 'message': 'Memory deleted successfully.'})

@app.route('/slideshow')
@login_required
def slideshow():
    db = get_db()
    memories = db.execute(
        'SELECT * FROM memories WHERE user_id = ? ORDER BY memory_date DESC',
        (session['user_id'],)
    ).fetchall()
    db.close()
    
    return render_template('slideshow.html', memories=memories)

# API routes for AJAX
@app.route('/api/memories/<int:memory_id>', methods=['GET'])
@login_required
def get_memory_api(memory_id):
    db = get_db()
    memory = db.execute(
        'SELECT * FROM memories WHERE id = ? AND user_id = ?',
        (memory_id, session['user_id'])
    ).fetchone()
    db.close()
    
    if not memory:
        return jsonify({'error': 'Memory not found'}), 404
    
    return jsonify({
        'id': memory['id'],
        'title': memory['title'],
        'description': memory['description'],
        'memory_date': memory['memory_date'],
        'image_path': memory['image_path'],
        'created_at': memory['created_at']
    })

# Initialize database on first run
if not os.path.exists('database.db'):
    init_db()

if __name__ == '__main__':
    # Get port from environment variable or use default
    port = int(os.environ.get('PORT', 5000))
    # Debug mode only in development
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)