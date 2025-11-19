import { motion } from 'framer-motion'
import { FaSpa, FaDumbbell, FaSwimmingPool, FaUtensils, FaWifi, FaCar, FaConciergeBell, FaGlassMartini } from 'react-icons/fa'
import './Amenities.css'

const amenitiesData = [
  {
    icon: <FaSpa />,
    title: 'Luxury Spa',
    description: 'Rejuvenate with our world-class spa treatments and wellness programs'
  },
  {
    icon: <FaDumbbell />,
    title: 'Fitness Center',
    description: 'State-of-the-art equipment with personal trainers available 24/7'
  },
  {
    icon: <FaSwimmingPool />,
    title: 'Infinity Pool',
    description: 'Stunning rooftop pool with panoramic city and ocean views'
  },
  {
    icon: <FaUtensils />,
    title: 'Fine Dining',
    description: 'Michelin-starred restaurants featuring international cuisine'
  },
  {
    icon: <FaWifi />,
    title: 'High-Speed WiFi',
    description: 'Complimentary ultra-fast internet throughout the resort'
  },
  {
    icon: <FaCar />,
    title: 'Valet Service',
    description: 'Premium valet parking and luxury car rental services'
  },
  {
    icon: <FaConciergeBell />,
    title: '24/7 Concierge',
    description: 'Dedicated staff ready to fulfill your every request'
  },
  {
    icon: <FaGlassMartini />,
    title: 'Rooftop Bar',
    description: 'Exclusive cocktail lounge with live entertainment'
  }
]

const Amenities = () => {
  return (
    <section className="amenities" id="amenities">
      <motion.div 
        className="amenities-header"
        initial={{ opacity: 0, y: 50 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        viewport={{ once: true }}
      >
        <h2 className="section-title">World-Class Amenities</h2>
        <p className="section-subtitle">Everything you need for an unforgettable stay</p>
      </motion.div>

      <div className="amenities-grid">
        {amenitiesData.map((amenity, index) => (
          <motion.div 
            key={index}
            className="amenity-card"
            initial={{ opacity: 0, scale: 0.9 }}
            whileInView={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5, delay: index * 0.1 }}
            viewport={{ once: true }}
            whileHover={{ scale: 1.05, y: -10 }}
          >
            <motion.div 
              className="amenity-icon"
              whileHover={{ rotate: 360 }}
              transition={{ duration: 0.6 }}
            >
              {amenity.icon}
            </motion.div>
            <h3 className="amenity-title">{amenity.title}</h3>
            <p className="amenity-description">{amenity.description}</p>
          </motion.div>
        ))}
      </div>

      <motion.div 
        className="experience-section"
        initial={{ opacity: 0, y: 50 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        viewport={{ once: true }}
      >
        <div className="experience-content">
          <h3 className="experience-title">The Meridian Experience</h3>
          <p className="experience-text">
            At The Grand Meridian Resort, we don't just offer accommodation – we create memories. 
            Every detail is meticulously crafted to ensure your stay transcends expectations. 
            From the moment you arrive, our dedicated team is committed to providing an experience 
            that epitomizes luxury, comfort, and sophistication.
          </p>
          <motion.button 
            className="experience-btn"
            whileHover={{ scale: 1.05, boxShadow: "0 20px 40px rgba(212, 175, 55, 0.4)" }}
            whileTap={{ scale: 0.95 }}
          >
            Discover More
          </motion.button>
        </div>
      </motion.div>
    </section>
  )
}

export default Amenities
