# Video to Text Transcriber

This is a simple web application that converts speech from a video file into text. You can upload a short video (less than 2 minutes), and the app will provide a written transcription of its audio.

***

## How to Run This Project

1.  **Install Libraries**
    Open your terminal and run the following command:
    ```bash
    pip install Flask moviepy SpeechRecognition
    ```

2.  **Start the Application**
    In the same terminal, run this command from your project folder:
    ```bash
    python app.py
    ```

3.  **Open in Browser**
    Go to `http://127.0.0.1:5000` in your web browser to use the application.

***

## How to Use the App

1.  Choose a video file that is less than 2 minutes long.
2.  Click the "Upload and Analyze" button.
3.  The transcribed text will appear on the next page.

***

## Technologies Used

* Python
* Flask (for the web server)
* MoviePy (for audio extraction)
* SpeechRecognition (for transcription)
* Bootstrap (for styling)