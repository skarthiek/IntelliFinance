#!/bin/bash

echo "🚀 Setting up IntelliFinance Project..."

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p backend/data/uploads
mkdir -p backend/data/vector_store

# Setup Backend
echo "🐍 Setting up Python backend..."
cd backend

# Create virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cat > .env << EOF
# API Keys (Replace with your actual API keys)
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here

# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434

# FastAPI Configuration
FASTAPI_HOST=localhost
FASTAPI_PORT=8000

# File Upload Configuration
MAX_FILE_SIZE=50000000
UPLOAD_DIRECTORY=./data/uploads

# FAISS Vector Store
VECTOR_STORE_PATH=./data/vector_store

# News API Configuration
NEWS_API_SOURCES=financial-post,reuters,bloomberg,yahoo-finance
EOF
    echo "⚠️  Please update the .env file with your actual API keys!"
fi

cd ..

# Setup Frontend
echo "⚛️ Setting up React frontend..."
cd frontend

# Install dependencies
echo "📦 Installing Node.js dependencies..."
npm install

cd ..

echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Update backend/.env with your actual API keys"
echo "2. Start the backend: cd backend && source venv/bin/activate && python main.py"
echo "3. Start the frontend: cd frontend && npm start"
echo ""
echo "🌐 The application will be available at:"
echo "   Frontend: http://localhost:3000"
echo "   Backend:  http://localhost:8000"
