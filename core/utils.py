# core/utils.py
import librosa
import soundfile as sf


def change_pitch(input_path, output_path, n_steps=5):
    y, sr = librosa.load(input_path, sr=None)  # sr=None preserves original sample rate
    y_shifted = librosa.effects.pitch_shift(y=y, sr=sr, n_steps=n_steps)
    sf.write(output_path, y_shifted, sr)
    return output_path
