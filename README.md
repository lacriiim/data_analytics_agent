# Data Analytics Agent

## Project Overview

This project is a web-based data analytics agent that allows users to upload CSV files and analyze them using natural language queries. The agent is powered by a LangChain-based AI model (Google Gemini 2.0 Flash) and provides a chat interface for users to interact with their data.

### Features

*   **CSV File Upload**: Users can upload CSV files up to 50MB.
*   **Natural Language Queries**: Analyze datasets using conversational English.
*   **Chat Interface**: View analysis history and interact with the agent in a chat-like interface.
*   **ReAct Agent**: The agent uses the ReAct pattern with custom tools for data operations.

## Prerequisites

*   Python 3.11+
*   Node.js 18+

## Setup Instructions

### Backend Setup

1.  **Create a virtual environment**:

    ```bash
    python -m venv venv
    ```

2.  **Activate the virtual environment**:

    *   **Windows**:

        ```bash
        .\venv\Scripts\activate
        ```

    *   **macOS/Linux**:

        ```bash
        source venv/bin/activate
        ```

3.  **Install dependencies**:

    ```bash
    pip install -r backend/requirements.txt
    ```

4.  **Configure environment variables**:

    Create a `.env` file in the `backend` directory and add your Google API key:

    ```
    GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    ```

5.  **Initialize the database**:

    The database will be automatically initialized when you run the Flask server.

6.  **Run the Flask server**:

    ```bash
    flask run
    ```

### Frontend Setup

1.  **Install dependencies**:

    ```bash
    cd frontend
    npm install
    ```

2.  **Run the development server**:

    ```bash
    npm run dev
    ```

## Usage Guide

1.  **Upload a CSV file**: Use the file upload component to select and upload your dataset.
2.  **Select a dataset**: Click on a dataset from the list of uploaded datasets.
3.  **Analyze the data**: Use the chat interface to ask questions about your data.

### Example Queries

*   "What are the columns in this dataset?"
*   "Show me statistics for all numeric columns"
*   "What's the correlation between column A and column B?"
*   "Are there any missing values?"
*   "What are the top 5 most common values in the category column?"
*   "Filter data where price > 100 and show count"

## Project Structure

```
data-analytics-agent/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── agent.py            # LangChain agent implementation
│   ├── tools.py            # Custom LangChain tools
│   ├── database.py         # SQLite database operations
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment variables template
│   └── uploads/            # CSV file storage
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── FileUpload.jsx
│   │   │   ├── ChatInterface.jsx
│   │   │   ├── DatasetList.jsx
│   │   │   └── Message.jsx
│   │   ├── services/
│   │   │   └── api.js          # Axios API configuration
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md               # Complete setup instructions
```

## API Endpoints

*   `POST /api/upload`: Upload a CSV file.
*   `GET /api/datasets`: Get a list of all uploaded datasets.
*   `POST /api/analyze`: Run an analysis on a dataset.
*   `GET /api/analyses/<dataset_id>`: Get the analysis history for a dataset.

## Troubleshooting

*   **CORS errors**: Ensure that the Flask server is running and that the `CORS` extension is properly configured.
*   **File upload errors**: Check the file size and type constraints.
*   **API key errors**: Make sure that your `GOOGLE_API_KEY` is correctly set in the `.env` file.

## Future Enhancements

*   **Data Visualization**: Add charts and graphs to visualize the analysis results.
*   **User Authentication**: Implement user accounts to manage datasets and analyses.
*   **More Tools**: Add more custom tools to the agent for more advanced data analysis.
*   **Streaming Responses**: Implement streaming for long-running agent responses.
