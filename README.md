# Ragflow - RAG Chatbot Application

A full-stack application with a FastAPI backend and React frontend for document-based question answering using RAG (Retrieval-Augmented Generation).

[Demo Video!!](https://drive.google.com/file/d/1aF64ftOIbme6XjhtmrT6V-9uK2eKqeRr/view?usp=sharing)

## Prerequisites

- Python 3.8+ installed
- Node.js and npm installed
- Google Gemini API key

## Setup Instructions

### 1. Backend Setup

```bash
cd Backend
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file in the `Backend` directory:

```
GOOGLE_API_KEY=your_google_api_key_here
```

Get your API key from: https://makersuite.google.com/app/apikey

### 3. Frontend Setup

```bash
cd Frontend
npm install
```

## Running the Application

### Option 1: Using Batch Scripts (Windows)

1. **Terminal 1 - Backend:**
   - Double-click `Backend/run_backend.bat` OR
   - Run: `cd Backend && run_backend.bat`

2. **Terminal 2 - Frontend:**
   - Double-click `Frontend/run_frontend.bat` OR
   - Run: `cd Frontend && run_frontend.bat`

### Option 2: Manual Commands

1. **Terminal 1 - Backend:**
   ```bash
   cd Backend
   uvicorn main:app --reload
   ```
   Backend will run at: `http://localhost:8000`

2. **Terminal 2 - Frontend:**
   ```bash
   cd Frontend
   npm run dev
   ```
   Frontend will run at: `http://localhost:5173` (or similar port)

### Option 3: Using PowerShell (Windows)

1. **Terminal 1 - Backend:**
   ```powershell
   cd Backend
   python -m uvicorn main:app --reload
   ```

2. **Terminal 2 - Frontend:**
   ```powershell
   cd Frontend
   npm run dev
   ```

## Accessing the Application

- **Frontend:** Open your browser and go to `http://localhost:5173`
- **Backend API:** Available at `http://localhost:8000`
- **API Documentation:** `http://localhost:8000/docs` (FastAPI Swagger UI)

## API Endpoints

- `POST /UploadFile` - Upload a PDF file and create a new chat
- `POST /chat` - Send a message to the chatbot
- `GET /get_conversations` - Get all conversations
- `GET /get_chat_by_id` - Get messages from a specific chat

## Troubleshooting

1. **Backend won't start:**
   - Make sure Python dependencies are installed: `pip install -r Backend/requirements.txt`
   - Check that `.env` file exists with `GOOGLE_API_KEY`

2. **Frontend won't start:**
   - Make sure Node.js dependencies are installed: `cd Frontend && npm install`
   - Check if port 5173 is already in use

3. **Connection errors:**
   - Ensure backend is running on port 8000
   - Check that CORS is enabled (already configured in `main.py`)

