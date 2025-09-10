from django.shortcuts import render, redirect
from django.core.files import File
from .models import AudioFile
from .utils import change_pitch
import os

# Create your views here.
# core/views.py (complete upload view)
import os
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.core.files import File
from .models import AudioFile
from .utils import change_pitch
from pydub import AudioSegment  # needs ffmpeg installed


def convert_to_wav(input_path):
    base, ext = os.path.splitext(input_path)
    if ext.lower() == '.wav':
        return input_path
    wav_path = base + '.wav'
    sound = AudioSegment.from_file(input_path)  # pydub uses ffmpeg
    sound.export(wav_path, format='wav')
    return wav_path


def upload_audio(request):
    if request.method == 'POST':
        audio = request.FILES['audio']
        obj = AudioFile.objects.create(original=audio)

        # Ensure original file is saved on disk
        input_path = obj.original.path

        # Convert to WAV if needed
        wav_input = convert_to_wav(input_path)

        # Build safe output path inside MEDIA_ROOT/processed/
        processed_dir = os.path.join(settings.MEDIA_ROOT, 'processed')
        os.makedirs(processed_dir, exist_ok=True)
        filename = os.path.splitext(os.path.basename(wav_input))[0] + '_processed.wav'
        output_path = os.path.join(processed_dir, filename)

        # Process (pitch shift)
        change_pitch(wav_input, output_path, n_steps=5)

        # Save processed file to the model (pass file content!)
        with open(output_path, 'rb') as f:
            obj.processed.save(filename, File(f), save=True)

        return redirect('result', pk=obj.id)

    return render(request, 'upload.html')


def result(request, pk):
    obj = AudioFile.objects.get(pk=pk)
    return render(request, 'result.html', {'audio': obj})
