import os
from pydub import AudioSegment

def compress_audio_files(directory_path):
    """
    Compress all audio files in a directory.
    """
    # Get a list of all audio files in the directory
    audio_files = [f for f in os.listdir(directory_path) if f.endswith('.mp3') or f.endswith('.wav') or f.endswith('.wma') or f.endswith('.m4a')]

    for audio_file in audio_files:
        print("Compressing", audio_file)
        # Load the audio file with pydub
        audio = AudioSegment.from_file(os.path.join(directory_path, audio_file))

        # Compress the audio file and save it with the original file name
        audio.export(os.path.join(directory_path, audio_file), format='mp3', bitrate='64k')

        # Delete the original audio object to free up resources
        del audio

    print('Done compressing audio files.')

# Example usage
directory_path = input('Enter the directory path: ')
compress_audio_files(directory_path)
