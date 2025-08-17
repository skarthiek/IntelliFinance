#!/usr/bin/env python3
"""
Simple test script to verify the backend can start properly
"""

import os
import sys
import asyncio
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        from app.services.rag_service import RAGService
        print("✅ RAGService imported successfully")
    except Exception as e:
        print(f"❌ RAGService import failed: {e}")
        return False
    
    try:
        from app.services.trade_agent_service import TradeAgentService
        print("✅ TradeAgentService imported successfully")
    except Exception as e:
        print(f"❌ TradeAgentService import failed: {e}")
        return False
    
    try:
        from app.services.flowchart_service import FlowchartService
        print("✅ FlowchartService imported successfully")
    except Exception as e:
        print(f"❌ FlowchartService import failed: {e}")
        return False
    
    try:
        from app.services.news_service import NewsService
        print("✅ NewsService imported successfully")
    except Exception as e:
        print(f"❌ NewsService import failed: {e}")
        return False
    
    try:
        from app.services.chat_service import ChatService
        print("✅ ChatService imported successfully")
    except Exception as e:
        print(f"❌ ChatService import failed: {e}")
        return False
    
    try:
        from app.utils.file_manager import FileManager
        print("✅ FileManager imported successfully")
    except Exception as e:
        print(f"❌ FileManager import failed: {e}")
        return False
    
    return True

def test_environment():
    """Test environment setup"""
    print("\n🔍 Testing environment...")
    
    # Check if .env file exists
    env_file = backend_path / ".env"
    if env_file.exists():
        print("✅ .env file exists")
    else:
        print("⚠️  .env file not found (will be created during setup)")
    
    # Check if data directories exist
    uploads_dir = backend_path / "data" / "uploads"
    vector_dir = backend_path / "data" / "vector_store"
    
    if uploads_dir.exists():
        print("✅ uploads directory exists")
    else:
        print("⚠️  uploads directory not found (will be created during setup)")
    
    if vector_dir.exists():
        print("✅ vector_store directory exists")
    else:
        print("⚠️  vector_store directory not found (will be created during setup)")
    
    return True

def test_fastapi_app():
    """Test if FastAPI app can be created"""
    print("\n🔍 Testing FastAPI app creation...")
    
    try:
        from main import app
        print("✅ FastAPI app created successfully")
        print(f"   Title: {app.title}")
        print(f"   Version: {app.version}")
        return True
    except Exception as e:
        print(f"❌ FastAPI app creation failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Testing IntelliFinance Backend Setup")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Please check your dependencies.")
        return False
    
    # Test environment
    test_environment()
    
    # Test FastAPI app
    if not test_fastapi_app():
        print("\n❌ FastAPI app test failed.")
        return False
    
    print("\n✅ All tests passed!")
    print("\n📋 Next steps:")
    print("1. Run ./setup.sh to install dependencies")
    print("2. Update backend/.env with your API keys")
    print("3. Run ./start_backend.sh to start the server")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
