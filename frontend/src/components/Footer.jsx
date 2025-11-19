import { motion } from 'framer-motion'
import { FaPhone, FaEnvelope, FaMapMarkerAlt, FaFacebookF, FaInstagram, FaTwitter, FaLinkedinIn } from 'react-icons/fa'
import './Footer.css'

const Footer = () => {
  return (
    <footer className="footer" id="contact">
      <div className="footer-content">
        <motion.div 
          className="footer-section"
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          viewport={{ once: true }}
        >
          <h3 className="footer-logo">
            The Grand Meridian
            <span className="footer-logo-sub">Resort</span>
          </h3>
          <p className="footer-description">
            Experience the pinnacle of luxury hospitality where every moment is crafted to perfection.
          </p>
          <div className="social-links">
            <motion.a 
              href="#" 
              className="social-link"
              whileHover={{ scale: 1.2, rotate: 360 }}
              transition={{ duration: 0.3 }}
            >
              <FaFacebookF />
            </motion.a>
            <motion.a 
              href="#" 
              className="social-link"
              whileHover={{ scale: 1.2, rotate: 360 }}
              transition={{ duration: 0.3 }}
            >
              <FaInstagram />
            </motion.a>
            <motion.a 
              href="#" 
              className="social-link"
              whileHover={{ scale: 1.2, rotate: 360 }}
              transition={{ duration: 0.3 }}
            >
              <FaTwitter />
            </motion.a>
            <motion.a 
              href="#" 
              className="social-link"
              whileHover={{ scale: 1.2, rotate: 360 }}
              transition={{ duration: 0.3 }}
            >
              <FaLinkedinIn />
            </motion.a>
          </div>
        </motion.div>

        <motion.div 
          className="footer-section"
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.1 }}
          viewport={{ once: true }}
        >
          <h4 className="footer-title">Quick Links</h4>
          <ul className="footer-links">
            <li><a href="#home">Home</a></li>
            <li><a href="#rooms">Suites</a></li>
            <li><a href="#amenities">Amenities</a></li>
            <li><a href="#contact">Contact</a></li>
            <li><a href="#">Gallery</a></li>
            <li><a href="#">Events</a></li>
          </ul>
        </motion.div>

        <motion.div 
          className="footer-section"
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          viewport={{ once: true }}
        >
          <h4 className="footer-title">Services</h4>
          <ul className="footer-links">
            <li><a href="#">Room Service</a></li>
            <li><a href="#">Spa & Wellness</a></li>
            <li><a href="#">Fine Dining</a></li>
            <li><a href="#">Conference Halls</a></li>
            <li><a href="#">Wedding Events</a></li>
            <li><a href="#">Airport Transfer</a></li>
          </ul>
        </motion.div>

        <motion.div 
          className="footer-section"
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.3 }}
          viewport={{ once: true }}
        >
          <h4 className="footer-title">Contact Us</h4>
          <div className="contact-info">
            <div className="contact-item">
              <FaMapMarkerAlt className="contact-icon" />
              <p>123 Luxury Avenue, Paradise City, PC 12345</p>
            </div>
            <div className="contact-item">
              <FaPhone className="contact-icon" />
              <p>+1 (555) 123-4567</p>
            </div>
            <div className="contact-item">
              <FaEnvelope className="contact-icon" />
              <p>info@grandmeridian.com</p>
            </div>
          </div>
        </motion.div>
      </div>

      <div className="footer-bottom">
        <div className="footer-bottom-content">
          <p>&copy; 2025 The Grand Meridian Resort. All rights reserved.</p>
          <div className="footer-bottom-links">
            <a href="#">Privacy Policy</a>
            <span className="separator">|</span>
            <a href="#">Terms of Service</a>
            <span className="separator">|</span>
            <a href="#">Cookie Policy</a>
          </div>
        </div>
      </div>
    </footer>
  )
}

export default Footer
