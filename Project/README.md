# Memory Journal

A beautiful, fully-functional web application for capturing and preserving your precious memories. Built with Flask, vanilla JavaScript, and modern CSS.

## Features

- 📝 **Full CRUD Operations**: Create, read, update, and delete memories
- 🔐 **Secure Authentication**: User registration and login with password hashing
- 📸 **Image Uploads**: Upload and store images with your memories
- 🎬 **Slideshow Mode**: Beautiful animated slideshow of your memories
- ✨ **Rich Animations**: Smooth transitions and micro-interactions
- 📱 **Responsive Design**: Works perfectly on all devices
- ♿ **Accessibility**: Keyboard navigation and reduced motion support
- 🎨 **Modern UI**: Clean, minimalist design with beautiful gradients

## Demo Credentials

- **Email**: `demo@example.com`
- **Password**: `DemoPass123`

## Quick Start

### 1. Setup Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Seed the Database

```bash
python seed_db.py
```

This will:
- Create the SQLite database
- Add demo users
- Generate sample memories with beautiful gradient images

### 4. Run the Application

```bash
python app.py
```

### 5. Access the Application

Open your browser and go to: `http://localhost:5000`

Login with the demo credentials above to start exploring!

## Project Structure

```
memory_journal/
├── app.py                 # Main Flask application
├── seed_db.py            # Database seeding script
├── requirements.txt      # Python dependencies
├── database.db           # SQLite database (created by seed_db.py)
├── README.md             # This file
├── static/               # Static files
│   ├── css/
│   │   └── styles.css    # Main stylesheet
│   ├── js/
│   │   └── main.js       # JavaScript functionality
│   └── images/           # Uploaded images
└── templates/            # HTML templates
    ├── layout.html       # Base template
    ├── home.html         # Homepage
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── memories.html     # Memories listing
    ├── new_memory.html   # Add memory form
    ├── edit_memory.html  # Edit memory form
    └── slideshow.html    # Slideshow page
```

## User Flows

### 1. Register & Login
- Register with email, display name, and password
- Automatic login after registration with welcome modal
- Secure password hashing with Werkzeug

### 2. Add Memory
- Title, description, date, and optional image
- Client-side validation with friendly error messages
- Image preview before upload
- Immediate appearance in memories list

### 3. Edit Memory
- Pre-filled forms with existing data
- Option to replace image
- Instant updates in the UI

### 4. Delete Memory
- Confirmation dialog for safety
- Smooth animated removal
- Undo option (coming soon)

### 5. Slideshow
- Auto-playing slideshow with configurable interval
- Play/pause, next/previous controls
- Keyboard navigation (arrow keys, spacebar)
- Progress bar and slide counter
- Animation toggle for accessibility

## Technical Details

### Backend
- **Framework**: Flask 2.3.3
- **Database**: SQLite with SQLAlchemy-style queries
- **Authentication**: Session-based with Flask sessions
- **Password Hashing**: Werkzeug's `generate_password_hash` and `check_password_hash`
- **File Uploads**: Secure file handling with `secure_filename`
- **Security**: CSRF protection, input validation, secure headers

### Frontend
- **HTML5**: Semantic markup with accessibility features
- **CSS3**: Modern features including Grid, Flexbox, custom properties
- **JavaScript (ES6+)**: Vanilla JS with classes and modules
- **Animations**: CSS transitions and keyframes
- **Responsive**: Mobile-first design with breakpoints
- **Accessibility**: ARIA labels, keyboard navigation, reduced motion support

### Database Schema
```sql
users:
- id (Primary Key)
- email (Unique)
- password_hash
- display_name
- created_at

memories:
- id (Primary Key)
- user_id (Foreign Key)
- title
- description
- memory_date
- image_path
- created_at
- updated_at
```

## Configuration

### Environment Variables
For production deployment, set these environment variables:

```bash
export FLASK_SECRET_KEY="your-secret-key"
export FLASK_ENV="production"
```

### Security Settings
In `app.py`, update these for production:
- `app.secret_key` - Use a strong random key
- `app.config['MAX_CONTENT_LENGTH']` - Adjust file upload limit
- Add CSRF protection
- Enable secure session cookies

## Customization

### Styling
- Modify `static/css/styles.css` for visual changes
- Update CSS custom properties in `:root` for color schemes
- Adjust animations in the animation section

### Features
- Add new fields to memory forms
- Implement memory categories or tags
- Add sharing functionality
- Export memories to PDF

## Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set environment variables
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Configure reverse proxy (Nginx)
4. Set up SSL certificates
5. Use a production database (PostgreSQL, MySQL)

### Platform-Specific Guides
- **Heroku**: Use Heroku CLI with Procfile
- **Railway**: Connect GitHub repo
- **Render**: Use web service with build command
- **DigitalOcean**: Use App Platform or Droplet

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. Feel free to use, modify, and distribute.

## Troubleshooting

### Common Issues

1. **Database errors**: Run `python seed_db.py` to recreate database
2. **Port already in use**: Change port in `app.py` or kill existing process
3. **Image upload fails**: Check `static/images` directory permissions
4. **CSS not loading**: Clear browser cache or check static file paths

### Debug Mode
Enable Flask debug mode by setting:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## Support

For issues, feature requests, or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Create an issue in the repository

---

**Happy Memory Keeping!** 📸✨