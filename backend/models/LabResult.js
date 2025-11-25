const mongoose = require('mongoose');

const labResultSchema = new mongoose.Schema({
  patient: { type: String, required: true },
  glucose: { type: Number, default: 0 },
  cholesterol: { type: Number, default: 0 },
  red_blood_cells: { type: Number, default: 0 },
  riskLevel: { type: String, default: 'Normal' },
  diseasePredictions: [{
    disease: String,
    probability: Number,
    severity: String
  }],
  source: { type: String, default: 'upload' }
}, { timestamps: true });

module.exports = mongoose.model('LabResult', labResultSchema);
