const mongoose = require('mongoose');

const xrayResultSchema = new mongoose.Schema({
  patient: { type: String, required: true },
  filename: { type: String },
  filePath: { type: String, required: true },
  riskLevel: { type: String, default: 'Normal' },
  source: { type: String, default: 'upload' }
}, { timestamps: true });

module.exports = mongoose.model('XRayResult', xrayResultSchema);
