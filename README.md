This is my final year major prioject in which I served as the Team Leader, managing project development, coordinating team activities, and overseeing the successful implementation of the project

# Sharely - Instagram-Like Social Media Platform

A Flask-based social media platform inspired by Instagram with full photo/video sharing, real-time messaging, and advanced AI content monitoring. Share your moments, connect with friends, and discover amazing content while staying protected by our intelligent content filtering system.

## 🚀 Features

### Core Instagram-Like Functionality
- **Photo & Video Sharing**: Upload and share high-quality photos and videos
- **Feed System**: Personalized feed showing posts from followed users
- **User Profiles**: Complete profile pages with bio, follower/following counts
- **Likes & Comments**: Engage with posts through likes and comments
- **Follow System**: Follow/unfollow users to customize your feed
- **Stories**: 24-hour temporary content sharing (UI ready)
- **Explore Page**: Discover trending content and new users
- **Direct Messaging**: Private messaging between users
- **Hashtags**: Tag posts and discover content by topics

### Advanced Features
- **Real-time Updates**: WebSocket-powered live interactions
- **File Upload**: Support for images (JPG, PNG, GIF) and videos (MP4, MOV)
- **Image Processing**: Automatic image optimization and resizing
- **Responsive Design**: Mobile-first approach works on all devices
- **Modern UI**: Instagram-inspired interface with smooth animations

### Security Features (Silent Background Monitoring)
- **AI Content Monitoring**: Silent detection of harmful content
- **Crime Detection**: Background analysis of posts and comments
- **Content Flagging**: Automatic flagging without user disruption
- **Safety Logging**: Comprehensive security event tracking
- **Community Protection**: Proactive harmful content prevention

### Technical Features
- **WebSocket Communication**: Real-time bidirectional communication
- **SQLite Database**: Lightweight database for users and messages
- **Responsive Design**: Mobile-first approach with modern CSS
- **Form Validation**: Client and server-side validation
- **Password Security**: Bcrypt hashing for secure password storage

## 🛠️ Technology Stack

### Backend
- **Flask** - Python web framework
- **Flask-SocketIO** - WebSocket support
- **Flask-SQLAlchemy** - Database ORM
- **Flask-Login** - User session management
- **Flask-WTF** - Form handling and validation
- **Bcrypt** - Password hashing

### Frontend
- **Bootstrap 5** - CSS framework
- **Socket.IO** - Real-time communication
- **AOS** - Animate On Scroll library
- **Font Awesome** - Icon library
- **Custom CSS** - Modern styling and animations

### Database
- **SQLite** - Lightweight database for development

### Crime Detection System

The AI-powered crime detection system monitors all conversations for:

- **Violence-related keywords**: kill, murder, attack, violence, etc.
- **Weapon mentions**: bomb, gun, knife, explosive, etc.
- **Criminal activities**: robbery, fraud, blackmail, kidnap, etc.
- **Illegal substances**: drugs, cocaine, heroin, etc.
- **Threatening language**: threat, harm, revenge, etc.

When harmful content is detected:
- ⚠️ **Instant Alert**: Modal popup appears with security warning
- 🚨 **Content Flagging**: Message is marked with warning indicator  
- 📱 **Browser Notification**: Desktop notification (if permissions granted)
- 📊 **Security Logging**: Event is logged for monitoring

### User Interface Features

#### Homepage
- Modern hero section with animated elements
- Feature showcase with security benefits
- Responsive design for all devices

#### Authentication
- Secure login/register forms with validation
- Password strength indicator
- Social login options (UI only)

#### Dashboard
- User list with online status indicators
- Security status monitoring
- Modern sidebar navigation

#### Chat Interface
- Real-time messaging with typing indicators
- Message timestamps and status
- Security alerts and flagged content warnings
- Mobile-responsive chat interface

## 📁 Project Structure

```
d:\mc0012/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Homepage
│   ├── login.html       # Login page
│   ├── register.html    # Registration page
│   ├── dashboard.html   # User dashboard
│   └── chat.html        # Chat interface
└── static/              # Static files
    ├── css/
    │   └── style.css    # Custom CSS styles
    └── js/
        └── main.js      # JavaScript functionality
```

## 🔒 Security Features

### Crime Detection Algorithm
- **Keyword Matching**: Pattern-based detection of harmful terms
- **Threat Level Analysis**: Severity scoring system
- **Real-time Processing**: Instant analysis of all messages
- **False Positive Reduction**: Context-aware keyword matching

### Data Protection
- **Password Hashing**: Bcrypt encryption for all passwords
- **Session Security**: Flask-Login session management
- **CSRF Protection**: Flask-WTF form protection
- **Input Validation**: Server-side validation for all inputs

### Privacy Considerations
- **Local Storage**: All data stored locally in SQLite
- **No External APIs**: Crime detection runs locally
- **User Control**: Users can see flagged content warnings
- **Transparent Logging**: Security events logged for review

## 📝 License

This project is created for educational and demonstration purposes. Feel free to modify and use according to your needs.

## 🔮 Future Enhancements

Potential improvements:
- **Machine Learning**: Advanced AI models for better detection
- **Multi-language Support**: Detect harmful content in multiple languages
- **User Reporting**: Allow users to report suspicious content
- **Admin Dashboard**: Management interface for administrators
- **File Sharing**: Support for image and file sharing
- **Group Chats**: Multi-user chat rooms
- **Push Notifications**: Mobile app notifications
- **Voice/Video Chat**: WebRTC integration

---

**SecureChat** - Making online communication safer with AI-powered security! 🛡️💬
