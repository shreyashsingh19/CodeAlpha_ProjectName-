# Music Generation with AI

This project was developed during my Artificial Intelligence Internship at CodeAlpha.

It uses an LSTM neural network to learn patterns from MIDI music files and generate new music.

## Python Version

Use:

```text
Python 3.11.9 (64-bit) 

Project Structure
Create the main folder:
Music_Generation_with_AI
Inside it, create:
Music_Generation_with_AI
│
├── dataset
│   ├── song1.mid
│   ├── song2.mid
│   └── song3.mid
│
├── train_music.py
├── generate_music.py

The dataset folder name must be:
dataset

Add .mid or .midi music files inside it.

How to Run

Open the Music_Generation_with_AI folder in VS Code.

Open the terminal in the same folder and install the libraries:
pip install music21 numpy tensorflow

Train the model:
python train_music.py

This creates:
music_model.keras
unique_notes.npy

Generate new music:
python generate_music.py

The output will be saved as:
generated_music.mid
Open the generated MIDI file using MuseScore or any MIDI player.

Technologies Used

Python, TensorFlow, Keras, Music21, NumPy and LSTM.

Internship

Completed as part of my Artificial Intelligence Internship at CodeAlpha.
