const express = require('express');

const app = express();

const port = process.env.PORT || 3000;

// Structured logging function
function log(level, message, data = {}) {
  console.log(JSON.stringify({
    timestamp: new Date().toISOString(),
    level,
    message,
    ...data
  }));
}

// Middleware for logging requests
app.use((req, res, next) => {
  log('info', 'Request received', { method: req.method, url: req.url });
  next();
});

// Root endpoint
app.get('/', (req, res) => {
  res.json({ status: 'OK', message: 'Cloud-Native Backend is running' });
});

// Health check endpoint
app.get('/health', (req, res) => {
  // In a real app, check database connections, external services, etc.
  res.status(200).json({ status: 'healthy' });
});

app.listen(port, () => {
  log('info', 'Server started', { port });
});