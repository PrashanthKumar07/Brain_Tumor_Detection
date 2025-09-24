#!/usr/bin/env python3
"""
Setup script to create the Flask project structure for Brain Tumor Detection System
Run this script to automatically create all necessary directories and files
"""

import os
import sqlite3

def create_project_structure():
    """Create the complete project structure"""
    
    # Define project structure
    directories = [
        'templates',
        'static',
        'static/css',
        'static/js',
        'static/uploads',
        'static/images'
    ]
    
    # Create directories
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    print("\n🎉 Project structure created successfully!")
    print("\n📁 Your project structure:")
    print("""
brain_tumor_detection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── setup_project.py      # This setup script
├── brain_tumor_detection.db  # SQLite database (created automatically)
├── templates/
│   ├── base.html         # Base template
│   ├── register.html     # Registration page
│   ├── login.html        # Login page
│   ├── home.html         # Home/dashboard page
│   ├── analysis.html     # Analysis page
│   └── database.html     # Database/results page
└── static/
    ├── css/              # Custom CSS files
    ├── js/               # Custom JavaScript files
    ├── uploads/          # Uploaded images storage
    └── images/           # Static images
    """)

def create_sample_data():
    """Create sample data in database"""
    try:
        conn = sqlite3.connect('brain_tumor_detection.db')
        c = conn.cursor()
        
        # Check if sample user already exists
        existing = c.execute('SELECT id FROM users WHERE username = ?', ('drjohn',)).fetchone()
        
        if not existing:
            # Create sample user
            from werkzeug.security import generate_password_hash
            password_hash = generate_password_hash('medical123')
            
            c.execute('''INSERT INTO users (full_name, username, email, password_hash) 
                         VALUES (?, ?, ?, ?)''', 
                     ('Dr. John Smith', 'drjohn', 'john@hospital.com', password_hash))
            
            conn.commit()
            print("✅ Sample user created: username='drjohn', password='medical123'")
        else:
            print("ℹ️  Sample user already exists")
            
        conn.close()
        
    except Exception as e:
        print(f"⚠️  Error creating sample data: {e}")

def create_gitignore():
    """Create .gitignore file"""
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
env.bak/
venv.bak/

# Flask
instance/
.webassets-cache

# Database
*.db
*.sqlite
*.sqlite3

# Uploads
static/uploads/*
!static/uploads/.gitkeep

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore_content)
    
    # Create .gitkeep for uploads directory
    with open('static/uploads/.gitkeep', 'w') as f:
        f.write('')
    
    print("✅ Created .gitignore file")

def create_readme():
    """Create README.md file"""
    readme_content = """# Brain Tumor Detection Through Retinal Analysis

An advanced Flask web application for detecting brain tumor indicators through retinal image analysis using deep learning and computer vision.

## Features

- 🔐 **User Authentication**: Secure registration and login system
- 🏠 **Dashboard**: Intuitive home interface with drag & drop image upload
- 🔬 **AI Analysis**: Advanced CNN-based retinal image processing
- 📊 **Results Database**: Comprehensive storage and retrieval of analysis results
- 🏥 **Medical Reports**: Detailed medical recommendations and findings

## Technology Stack

- **Backend**: Flask, Python, SQLite
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **AI/ML**: OpenCV, NumPy, PIL (Pillow)
- **Database**: SQLite with secure user management

## Installation & Setup

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd brain_tumor_detection

# Or download and extract the ZIP file
```

### 2. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\\Scripts\\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
```bash
python setup_project.py
```

### 5. Run the Application
```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## Usage

### First Time Setup
1. **Register**: Create a new account with your details
2. **Login**: Use your credentials to access the system
3. **Upload**: Drag & drop or click to upload retinal images
4. **Analyze**: Start the AI analysis process
5. **Results**: View detailed analysis results and medical recommendations
6. **Database**: Access your complete analysis history

### Sample Account
- **Username**: `drjohn`
- **Password**: `medical123`

## Medical Analysis Pipeline

1. **Image Validation**: Verify image format and quality
2. **Preprocessing**: Resize, normalize, and apply CLAHE enhancement
3. **Feature Extraction**: Detect papilledema and analyze RNFL patterns
4. **CNN Prediction**: AI-powered brain tumor indicator detection
5. **Report Generation**: Comprehensive medical analysis and recommendations

## Project Structure

```
brain_tumor_detection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── setup_project.py      # Project setup script
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── register.html     # User registration
│   ├── login.html        # User login
│   ├── home.html         # Dashboard/upload
│   ├── analysis.html     # Analysis interface
│   └── database.html     # Results database
└── static/              # Static assets
    ├── uploads/         # Uploaded images
    └── css/            # Custom styles
```

## Development

### Running in Development Mode
```bash
export FLASK_ENV=development  # Linux/macOS
set FLASK_ENV=development     # Windows
python app.py
```

### Database Management
The application uses SQLite for data storage. The database file `brain_tumor_detection.db` is created automatically.

## Security Features

- ✅ Password hashing with Werkzeug
- ✅ Session management
- ✅ File upload validation
- ✅ SQL injection prevention
- ✅ User data isolation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational and research purposes.

## Support

For issues and questions, please create an issue in the repository.

---

**Note**: This is a demonstration system. For production use, additional security measures, testing, and medical validation would be required.
"""
    
    with open('README.md', 'w') as f:
        f.write(readme_content)
    
    print("✅ Created README.md file")

if __name__ == "__main__":
    print("🚀 Setting up Brain Tumor Detection Flask Project...")
    print("=" * 60)
    
    create_project_structure()
    create_gitignore()
    create_readme()
    
    # Initialize database
    print("\n📦 Initializing database...")
    try:
        from app import init_db
        init_db()
        print("✅ Database initialized successfully")
        create_sample_data()
    except ImportError:
        print("⚠️  Database will be initialized when you first run app.py")
    
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETE!")
    print("\n📋 Next Steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run the application: python app.py")
    print("3. Open browser to: http://localhost:5000")
    print("4. Use sample account: username='drjohn', password='medical123'")
    print("\n✨ Happy coding!")