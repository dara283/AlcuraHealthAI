const { contextBridge, ipcRenderer } = require('electron');

// Expose protected methods that allow the renderer process to use
// the ipcRenderer without exposing the entire object
contextBridge.exposeInMainWorld('electronAPI', {
  selectFolder: () => ipcRenderer.invoke('select-folder'),
  onFileProcessed: (callback) => ipcRenderer.on('file-processed', callback),
  removeAllListeners: (channel) => ipcRenderer.removeAllListeners(channel)
});