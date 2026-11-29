// Import required modules
const express = require('express');
const bodyParser = require('body-parser');
const { OpenAI } = require('openai');
require('dotenv').config();

// Validate API key
if (!process.env.OPENAI_API_KEY) {
  console.error('Error: Missing OPENAI_API_KEY in environment variables.');
  process.exit(1); // Exit if the API key is not set
}

// Initialize OpenAI API
const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
  timeout: 20000,
  maxRetries: 0,
});
const defaultModel = 'gpt-6-luna';
const model = process.env.OPENAI_MODEL || defaultModel;
const effort = process.env.OPENAI_REASONING_EFFORT || (model === defaultModel ? 'none' : undefined);

// Create an Express app
const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(bodyParser.json());
app.use(express.static('public')); // Serve static files like index.html

// Health check endpoint
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'OK', message: 'Server is healthy!' });
});

// Chat endpoint
app.post('/chat', async (req, res) => {
  const { message } = req.body;

  // Validate input
  if (!message || typeof message !== 'string') {
    return res.status(400).json({ error: 'Invalid or missing "message" in request body.' });
  }

  try {
    // Call OpenAI API
    const response = await openai.responses.create({
      model,
      input: message,
      ...(effort ? { reasoning: { effort } } : {}),
      max_output_tokens: 1600,
      store: false,
    });
    const output = response.output_text?.trim();
    if (output && response.status === 'completed') {
      return res.json({ response: output });
    }
    if (output && response.status === 'incomplete' && response.incomplete_details?.reason === 'max_output_tokens') {
      return res.json({ response: output + '\n\n*Response truncated at the output limit.*' });
    }
    return res.status(502).json({ error: 'Failed to process your request.' });
  } catch (error) {
    console.error('Error connecting to OpenAI API:', error.name);

    // Send error response to the client
    res.status(500).json({ error: 'Failed to process your request.' });
  }
});

// Start the server
app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});
