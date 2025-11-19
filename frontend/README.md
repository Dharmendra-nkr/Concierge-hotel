# The Grand Meridian Resort - Premium Hotel Website

A stunning, modern, and luxurious hotel website built with React and featuring premium design, smooth animations, and an AI concierge chatbot named "Marvis".

## ✨ Features

### 🏨 Core Features
- **Premium Hero Section** - Stunning full-screen hero with gradient overlays and smooth animations
- **Luxury Rooms Showcase** - Beautiful room cards with hover effects showcasing Presidential Suite, Ocean View Suite, Grand Deluxe Room, and Royal Penthouse
- **World-Class Amenities** - Interactive amenity cards featuring spa, fitness center, infinity pool, fine dining, and more
- **AI Concierge Chat** - Floating chatbot "Marvis" for bookings and guest queries (ready for FastAPI integration)
- **Responsive Navigation** - Elegant navbar with smooth scroll effects and mobile menu
- **Premium Footer** - Comprehensive footer with contact information, quick links, and social media

### 🎨 Design Highlights
- **Premium Typography** - Playfair Display for headings, Montserrat for body text
- **Vibrant Color Palette** - Gold (#d4af37), Cream (#f4e5c2), Deep Black (#0a0a0a)
- **Smooth Animations** - Framer Motion for fluid transitions and micro-interactions
- **Stunning Visuals** - High-quality hotel imagery from Unsplash
- **Modern UI/UX** - Glassmorphism, gradient backgrounds, and premium spacing

## 🚀 Tech Stack

- **React 18** - Modern React with Hooks
- **Vite** - Lightning-fast build tool and dev server
- **Framer Motion** - Production-ready animation library
- **React Icons** - Beautiful icon library
- **CSS3** - Modern CSS with gradients, animations, and flexbox/grid

## 📦 Installation

1. **Navigate to the frontend directory:**
   ```bash
   cd "d:\Ai conceirge\hotel\frontend"
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

4. **Open your browser:**
   Navigate to `http://localhost:5173/`

## 🏗️ Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx          # Premium navigation bar
│   │   ├── Navbar.css
│   │   ├── Hero.jsx            # Hero section with CTA
│   │   ├── Hero.css
│   │   ├── Rooms.jsx           # Room showcase cards
│   │   ├── Rooms.css
│   │   ├── Amenities.jsx       # Hotel amenities grid
│   │   ├── Amenities.css
│   │   ├── ChatBot.jsx         # Marvis AI chatbot
│   │   ├── ChatBot.css
│   │   ├── Footer.jsx          # Footer with contact info
│   │   └── Footer.css
│   ├── App.jsx                 # Main application component
│   ├── App.css                 # Global styles
│   └── main.jsx                # Application entry point
├── index.html                  # HTML template with Google Fonts
├── package.json                # Dependencies and scripts
└── vite.config.js             # Vite configuration
```

## 🤖 Marvis - AI Concierge

The website features **Marvis**, an AI concierge assistant that helps guests with:
- Room bookings and reservations
- Hotel amenities information
- Dining recommendations
- General inquiries

### Current Implementation
- Floating chat button with pulse animation
- Beautiful chat interface with message bubbles
- Typing indicators
- User/bot message distinction
- Mock responses (ready for FastAPI backend integration)

### Future Integration (FastAPI)
The chatbot is designed to connect with a FastAPI backend for:
- Natural language processing
- Booking management
- Query handling
- Real-time assistance

## 🎨 Color Palette

- **Primary Gold:** `#d4af37` - Luxury and elegance
- **Cream:** `#f4e5c2` - Soft sophistication
- **Deep Black:** `#0a0a0a` - Premium depth
- **Dark Blue:** `#1a1a2e` - Rich contrast
- **Accent Blue:** `#16213e` - Modern touch

## 🌟 Key Components

### 1. Navigation Bar
- Fixed position with scroll effects
- Smooth transitions and hover animations
- Mobile-responsive hamburger menu
- Golden gradient logo

### 2. Hero Section
- Full-screen immersive experience
- Parallax background effect
- Call-to-action buttons
- Marvis introduction banner

### 3. Rooms Section
- Grid layout with hover effects
- High-quality room imagery
- Price display and features
- Smooth image zoom on hover

### 4. Amenities Section
- Icon-based feature cards
- Rotating icon animations on hover
- Descriptive text for each amenity
- "Meridian Experience" highlight section

### 5. ChatBot (Marvis)
- Floating action button
- Animated chat window
- Message history
- User-friendly input interface

### 6. Footer
- Multi-column layout
- Social media links with hover effects
- Contact information
- Quick navigation links

## 📱 Responsive Design

The website is fully responsive across all devices:
- **Desktop:** Full featured experience (1400px+ optimal)
- **Tablet:** Adapted layouts (768px - 1400px)
- **Mobile:** Single column, touch-friendly (< 768px)

## 🔧 Available Scripts

```bash
# Development server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## 🎯 Future Enhancements

1. **Backend Integration**
   - Connect Marvis to FastAPI backend
   - Implement real booking system
   - Add user authentication

2. **Additional Features**
   - Room availability calendar
   - Virtual 360° tours
   - Guest reviews section
   - Gallery lightbox
   - Multi-language support

3. **Performance**
   - Image optimization
   - Lazy loading
   - Code splitting
   - PWA implementation

## 🌐 Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Opera

---

**Built with ❤️ using React & Vite**

*Experience luxury redefined at The Grand Meridian Resort*
