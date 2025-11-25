const mongoose = require('mongoose');

const patientSchema = new mongoose.Schema({
  name: { type: String, required: true },
  dob: { type: Date },
  patientId: { type: String, unique: true, required: true }
}, { timestamps: true });

module.exports = mongoose.model('Patient', patientSchema);
  