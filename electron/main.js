try {
  const { app, BrowserWindow, ipcMain, dialog } = require('electron');
  const path = require('path');

  let mainWindow;

  function createWindow() {
    mainWindow = new BrowserWindow({
      width: 1400,
      height: 900,
      webPreferences: {
        nodeIntegration: false,
        contextIsolation: true,
        preload: path.join(__dirname, 'preload.js'),
        webSecurity: false
      },
      title: 'AlcuraHealth AI',
      show: false
    });

    mainWindow.loadURL('http://localhost:5173');
    
    mainWindow.once('ready-to-show', () => {
      mainWindow.show();
    });
  }

  if (app) {
    app.whenReady().then(createWindow);
    
    app.on('window-all-closed', () => {
      if (process.platform !== 'darwin') {
        app.quit();
      }
    });
    
    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) {
        createWindow();
      }
    });
  }

  if (ipcMain) {
    ipcMain.handle('select-folder', async () => {
      const result = await dialog.showOpenDialog(mainWindow, {
        properties: ['openDirectory']
      });
      return result.canceled ? null : result.filePaths[0];
    });
  }
} catch (error) {
  console.error('Electron error:', error);
}