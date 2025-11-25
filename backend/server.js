const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware (must be before routes)
app.use(cors());
app.use(express.json());

// Routes
const apiRoutes = require('./routes/api');
app.use('/api', apiRoutes);

// Test route
app.get('/', (req, res) => {
  res.send('Alcura HealthAI Backend is Running');
});

// Connect to MongoDB
mongoose
  .connect(process.env.MONGO_URI) // no options needed
  .then(() => console.log('✅ MongoDB connected'))
  .catch(err => console.error('❌ MongoDB connection error:', err));


app.get("/api/test", (req, res) => {
  res.json({ message: "✅ Connected to Node backend successfully!" });
});

// Start server
app.listen(PORT, () => {
  console.log(`🚀 Backend server running on port ${PORT}`);
});
