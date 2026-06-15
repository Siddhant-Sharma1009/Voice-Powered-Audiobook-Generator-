from pydub import AudioSegment
import os


def merge_audio(
    files,
    output_file="audio/final_audiobook.mp3"
):

    os.makedirs("audio", exist_ok=True)

    combined = AudioSegment.empty()

    for file in files:

        audio = AudioSegment.from_mp3(file)

        combined += audio

    combined.export(
        output_file,
        format="mp3"
    )

    return output_file