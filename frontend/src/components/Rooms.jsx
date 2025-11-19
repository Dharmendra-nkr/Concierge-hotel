import { motion } from 'framer-motion'
import { useState } from 'react'
import './Rooms.css'

const roomsData = [
  {
    id: 1,
    name: 'Presidential Suite',
    image: 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?q=80&w=2070',
    description: 'Ultimate luxury with panoramic city views',
    price: '$2,500',
    size: '200 sqm',
    features: ['King Bed', 'Private Terrace', 'Butler Service', 'Jacuzzi']
  },
  {
    id: 2,
    name: 'Ocean View Suite',
    image: 'https://images.unsplash.com/photo-1590490360182-c33d57733427?q=80&w=2074',
    description: 'Breathtaking ocean views and modern elegance',
    price: '$1,800',
    size: '150 sqm',
    features: ['King Bed', 'Ocean View', 'Mini Bar', 'Spa Bath']
  },
  {
    id: 3,
    name: 'Grand Deluxe Room',
    image: 'https://images.unsplash.com/photo-1611892440504-42a792e24d32?q=80&w=2070',
    description: 'Sophisticated comfort with premium amenities',
    price: '$1,200',
    size: '100 sqm',
    features: ['Queen Bed', 'City View', 'Work Desk', 'Rain Shower']
  },
  {
    id: 4,
    name: 'Royal Penthouse',
    image: 'https://images.unsplash.com/photo-1631049307264-da0ec9d70304?q=80&w=2070',
    description: 'Exclusive penthouse with private infinity pool',
    price: '$5,000',
    size: '350 sqm',
    features: ['Master Suite', 'Private Pool', 'Wine Cellar', 'Cinema Room']
  }
]

const Rooms = () => {
  const [hoveredRoom, setHoveredRoom] = useState(null)

  return (
    <section className="rooms" id="rooms">
      <motion.div 
        className="rooms-header"
        initial={{ opacity: 0, y: 50 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        viewport={{ once: true }}
      >
        <h2 className="section-title">Our Exquisite Suites</h2>
        <p className="section-subtitle">Discover your perfect sanctuary</p>
      </motion.div>

      <div className="rooms-grid">
        {roomsData.map((room, index) => (
          <motion.div 
            key={room.id}
            className="room-card"
            initial={{ opacity: 0, y: 50 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: index * 0.2 }}
            viewport={{ once: true }}
            onMouseEnter={() => setHoveredRoom(room.id)}
            onMouseLeave={() => setHoveredRoom(null)}
            whileHover={{ y: -10 }}
          >
            <div className="room-image-container">
              <img src={room.image} alt={room.name} className="room-image" />
              <div className={`room-overlay ${hoveredRoom === room.id ? 'active' : ''}`}>
                <motion.button 
                  className="view-details-btn"
                  whileHover={{ scale: 1.1 }}
                  whileTap={{ scale: 0.9 }}
                >
                  View Details
                </motion.button>
              </div>
            </div>
            
            <div className="room-info">
              <div className="room-header-info">
                <h3 className="room-name">{room.name}</h3>
                <span className="room-price">{room.price}<span className="price-night">/night</span></span>
              </div>
              
              <p className="room-description">{room.description}</p>
              
              <div className="room-details">
                <span className="room-size">📐 {room.size}</span>
              </div>

              <div className="room-features">
                {room.features.map((feature, idx) => (
                  <span key={idx} className="feature-tag">{feature}</span>
                ))}
              </div>

              <motion.button 
                className="reserve-btn"
                whileHover={{ scale: 1.03 }}
                whileTap={{ scale: 0.97 }}
              >
                Reserve Now
              </motion.button>
            </div>
          </motion.div>
        ))}
      </div>
    </section>
  )
}

export default Rooms
