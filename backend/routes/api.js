const express = require('express');
const router = express.Router();
const multer = require('multer');
const axios = require('axios');
const Patient = require('../models/Patient');
const LabResult = require('../models/LabResult');
const XRayResult = require('../models/XRayResult');

// Configure multer for file uploads
const upload = multer({ dest: 'uploads/' });

// Dashboard summary endpoint
router.get('/dashboard-summary', async (req, res) => {
  try {
    const totalPatients = await Patient.countDocuments();
    const totalLabs = await LabResult.countDocuments();
    const totalXrays = await XRayResult.countDocuments();
    const atRisk = await Patient.countDocuments({ riskLevel: 'High' });
    const abnormalLabs = await LabResult.countDocuments({ riskLevel: 'High' });
    const abnormalXrays = await XRayResult.countDocuments({ riskLevel: 'High' });

    res.json({
      totalPatients,
      totalLabs,
      totalXrays,
      atRisk,
      abnormalLabs,
      abnormalXrays
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get all patients
router.get('/patients', async (req, res) => {
  try {
    const patients = await Patient.find().sort({ createdAt: -1 });
    res.json(patients);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Clear all data (for presentation reset)
router.delete('/reset-all', async (req, res) => {
  try {
    await LabResult.deleteMany({});
    await XRayResult.deleteMany({});
    await Patient.deleteMany({});
    res.json({ message: 'All data cleared successfully' });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Create patient
router.post('/patients', async (req, res) => {
  try {
    const patient = new Patient(req.body);
    await patient.save();
    res.status(201).json(patient);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

// Get lab results
router.get('/lab', async (req, res) => {
  try {
    const labResults = await LabResult.find().sort({ createdAt: -1 });
    res.json(labResults);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Upload and analyze lab data
router.post('/lab', upload.single('file'), async (req, res) => {
  try {
    console.log('Full request:', { body: req.body, headers: req.headers });
    
    if (!req.body) {
      return res.status(400).json({ error: 'No data received' });
    }
    
    const { patient, glucose, cholesterol, red_blood_cells } = req.body;
    
    if (!patient) {
      return res.status(400).json({ error: 'Patient ID is required' });
    }
    
    // Send to AI service for analysis
    const aiResponse = await axios.post('http://localhost:8000/analyze-lab', {
      patient: patient,
      glucose: parseFloat(glucose) || 0,
      cholesterol: parseFloat(cholesterol) || 0,
      red_blood_cells: parseFloat(red_blood_cells) || 0
    });

    // Save to database
    const labResult = new LabResult({
      patient: patient,
      glucose: parseFloat(glucose) || 0,
      cholesterol: parseFloat(cholesterol) || 0,
      red_blood_cells: parseFloat(red_blood_cells) || 0,
      riskLevel: aiResponse.data.riskLevel,
      diseasePredictions: aiResponse.data.diseasePredictions || [],
      source: 'upload'
    });

    await labResult.save();
    res.status(201).json(labResult);
  } catch (error) {
    console.error('Lab processing error:', error.message);
    res.status(500).json({ error: error.message });
  }
});

// Get X-ray results
router.get('/xray', async (req, res) => {
  try {
    const xrayResults = await XRayResult.find().sort({ createdAt: -1 });
    res.json(xrayResults);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Upload and analyze X-ray
router.post('/xray', upload.single('file'), async (req, res) => {
  try {
    const { patient } = req.body;
    const file = req.file;

    if (!file) {
      return res.status(400).json({ error: 'No file uploaded' });
    }

    // Send to AI service for analysis
    const FormData = require('form-data');
    const fs = require('fs');
    const formData = new FormData();
    formData.append('file', fs.createReadStream(file.path));
    formData.append('patient', patient);

    const aiResponse = await axios.post('http://localhost:8000/analyze-xray', formData, {
      headers: formData.getHeaders()
    });

    // Save to database
    const xrayResult = new XRayResult({
      patient,
      filename: file.originalname,
      filePath: file.path,
      riskLevel: aiResponse.data.riskLevel,
      source: 'upload'
    });

    await xrayResult.save();
    res.status(201).json(xrayResult);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Details endpoints
router.get('/details/patients', async (req, res) => {
  try {
    const patients = await Patient.find().sort({ createdAt: -1 });
    res.json(patients);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.get('/details/lab', async (req, res) => {
  try {
    const labResults = await LabResult.find().sort({ createdAt: -1 });
    res.json(labResults);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.get('/details/xray', async (req, res) => {
  try {
    const xrayResults = await XRayResult.find().sort({ createdAt: -1 });
    res.json(xrayResults);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Folder monitoring endpoints
const fs = require('fs');
const path = require('path');
const chokidar = require('chokidar');

let labWatcher = null;
let xrayWatcher = null;

// Start monitoring lab folder
router.post('/monitor/lab', (req, res) => {
  const { folderPath } = req.body;
  
  if (labWatcher) {
    labWatcher.close();
  }
  
  labWatcher = chokidar.watch(folderPath, {
    ignored: /^\./,
    persistent: true
  });
  
  labWatcher.on('add', async (filePath) => {
    console.log('New lab file detected:', filePath);
    await processLabFile(filePath);
  });
  
  res.json({ message: 'Lab folder monitoring started', path: folderPath });
});

// Start monitoring X-ray folder
router.post('/monitor/xray', (req, res) => {
  const { folderPath } = req.body;
  
  if (xrayWatcher) {
    xrayWatcher.close();
  }
  
  xrayWatcher = chokidar.watch(folderPath, {
    ignored: /^\./,
    persistent: true
  });
  
  xrayWatcher.on('add', async (filePath) => {
    console.log('New X-ray file detected:', filePath);
    await processXrayFile(filePath);
  });
  
  res.json({ message: 'X-ray folder monitoring started', path: folderPath });
});

// Process lab file function
async function processLabFile(filePath) {
  try {
    console.log('🔍 Processing lab file:', filePath);
    const ext = path.extname(filePath).toLowerCase();
    let labData = {};
    
    if (ext === '.json') {
      const fileContent = fs.readFileSync(filePath, 'utf8');
      labData = JSON.parse(fileContent);
    } else if (ext === '.csv' || ext === '.txt') {
      // Simple CSV parsing - customize based on your format
      const fileContent = fs.readFileSync(filePath, 'utf8');
      const lines = fileContent.trim().split('\n');
      
      if (lines.length >= 1) {
        // Check if first line is header or data
        const firstLine = lines[0].split(',');
        let dataLine = firstLine;
        
        // If first value looks like a header, use second line
        if (isNaN(parseFloat(firstLine[1])) && lines.length > 1) {
          dataLine = lines[1].split(',');
        }
        
        labData = {
          patient: dataLine[0]?.trim() || path.basename(filePath, ext),
          glucose: parseFloat(dataLine[1]) || 0,
          cholesterol: parseFloat(dataLine[2]) || 0,
          red_blood_cells: parseFloat(dataLine[3]) || 0
        };
      }
    }
    
    console.log('🤖 Sending to AI:', labData);
    // Send to AI for analysis
    const aiResponse = await axios.post('http://localhost:8000/analyze-lab', labData);
    console.log('✅ AI Response:', aiResponse.data);
    
    // Save to database
    const labResult = new LabResult({
      patient: labData.patient,
      glucose: labData.glucose || 0,
      cholesterol: labData.cholesterol || 0,
      red_blood_cells: labData.red_blood_cells || 0,
      riskLevel: aiResponse.data.riskLevel,
      diseasePredictions: aiResponse.data.diseasePredictions || [],
      source: 'folder_monitor',
      filePath: filePath
    });
    
    await labResult.save();
    console.log('✅ Lab file processed:', path.basename(filePath), 'Risk:', aiResponse.data.riskLevel);
    console.log('💾 Saved to database:', labResult._id);
    
  } catch (error) {
    console.error('❌ Error processing lab file:', error.message);
  }
}

// Process X-ray file function
async function processXrayFile(filePath) {
  try {
    console.log('🔍 Processing X-ray file:', filePath);
    const ext = path.extname(filePath).toLowerCase();
    const imageExts = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.dcm'];
    
    if (!imageExts.includes(ext)) {
      return; // Skip non-image files
    }
    
    // Extract patient ID from filename (e.g., "patient123_xray.jpg")
    const filename = path.basename(filePath);
    const patientId = filename.split('_')[0] || 'Unknown';
    
    // Send to AI for analysis
    const FormData = require('form-data');
    const formData = new FormData();
    formData.append('file', fs.createReadStream(filePath));
    formData.append('patient', patientId);
    
    const aiResponse = await axios.post('http://localhost:8000/analyze-xray', formData, {
      headers: formData.getHeaders()
    });
    
    // Save to database
    const xrayResult = new XRayResult({
      patient: patientId,
      filename: filename,
      filePath: filePath,
      riskLevel: aiResponse.data.riskLevel,
      source: 'folder_monitor'
    });
    
    await xrayResult.save();
    console.log('✅ X-ray file processed:', filename, 'Risk:', aiResponse.data.riskLevel);
    console.log('💾 Saved to database:', xrayResult._id);
    
  } catch (error) {
    console.error('❌ Error processing X-ray file:', error.message);
  }
}

module.exports = router;