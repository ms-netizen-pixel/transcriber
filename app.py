import os
from flask import Flask, render_template, request, redirect, url_for
from moviepy.editor import VideoFileClip
import speech_recognition as sr

app = Flask(__name__)
# Folder to store uploaded files
app.config['UPLOAD_FOLDER'] = 'uploads'
# Maximum duration in seconds (2 minutes)
MAX_VIDEO_DURATION = 120

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_video():
    # Check if a file was uploaded
    if 'video' not in request.files:
        return redirect(url_for('index'))
    
    video_file = request.files['video']
    
    if video_file.filename == '':
        return redirect(url_for('index'))

    # Save the uploaded video to the uploads folder
    video_path = os.path.join(app.config['UPLOAD_FOLDER'], video_file.filename)
    video_file.save(video_path)

    # Check video duration before processing
    try:
        video = VideoFileClip(video_path)
        if video.duration > MAX_VIDEO_DURATION:
            return render_template('result.html', transcript="Error: Video is longer than 2 minutes. Please upload a shorter video.")
        
        # Call the function to process the video
        transcript = process_video(video_path)
        
    except Exception as e:
        # General error handling for video processing
        transcript = f"Unable to process video: {str(e)}"

    # Render the result.html template with the generated transcript or error message
    return render_template('result.html', transcript=transcript)

def process_video(video_path):
    try:
        # Extract audio from video
        video = VideoFileClip(video_path)
        audio_path = os.path.splitext(video_path)[0] + ".wav"
        video.audio.write_audiofile(audio_path)

        # Use speech recognition to convert audio to text
        recognizer = sr.Recognizer()
        with sr.AudioFile(audio_path) as audio_file:
            audio_data = recognizer.record(audio_file)
        
        transcript = recognizer.recognize_google(audio_data)

        # Optional: delete audio file after processing
        os.remove(audio_path)
        
        return transcript
        
    except sr.UnknownValueError:
        return "Unable to produce transcript: Audio not clear enough to transcribe."
    except sr.RequestError:
        return "Unable to produce transcript: Speech recognition service not available."
    except Exception as e:
        return f"Error in processing audio: {str(e)}"

if __name__ == '__main__':
    # Make sure the 'uploads' directory exists
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=True)