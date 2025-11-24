🪶 LangChain Text Summarizer

A Streamlit-based web application that leverages LangChain and Groq's LLM (Gemma2-9b-it) to summarize content from YouTube videos or any generic website URL.

Features

YouTube Summarization: Extracts transcripts from YouTube videos and generates a concise 300-word summary.

Website Summarization: Scrapes text content from valid website URLs and summarizes it.

Fast Inference: Uses the Groq API for rapid LLM responses.

Streamlit Interface: Simple, user-friendly UI for inputting URLs and API keys.

Prerequisites

Python 3.8 or higher

A Groq API Key

Installation

Clone the repository:

git clone <repository-url>
cd <repository-directory>


Create a virtual environment (optional but recommended):

python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate


Install the dependencies:

pip install -r requirements.txt


Usage

Run the Streamlit app:

streamlit run app.py


Using the App:

Open your browser to the URL shown in the terminal (usually http://localhost:8501).

Open the Settings sidebar.

Enter your Groq API Key.

Paste a YouTube Video URL or a Website URL into the main input field.

Click "Summarize the content from the URL..".

Project Structure

app.py: The main application script containing the Streamlit UI and LangChain logic.

requirements.txt: List of Python dependencies required to run the app.

Technologies Used

Streamlit

LangChain

Groq

Unstructured (for URL parsing)

YouTube Transcript API