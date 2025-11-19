import { useState } from 'react'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import Rooms from './components/Rooms'
import Amenities from './components/Amenities'
import Footer from './components/Footer'
import ChatBot from './components/ChatBot'
import './App.css'

function App() {
  return (
    <div className="App">
      <Navbar />
      <Hero />
      <Rooms />
      <Amenities />
      <Footer />
      <ChatBot />
    </div>
  )
}

export default App
