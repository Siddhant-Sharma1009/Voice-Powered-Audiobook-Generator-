from gtts import gTTS
import os


def clear_old_audio():

    folder = "audio/chunks"

    os.makedirs(folder, exist_ok=True)

    for file in os.listdir(folder):

        if file.endswith(".mp3"):
            os.remove(
                os.path.join(folder, file)
            )


def generate_audio(
    sentences,
    language="en",
    slow=False
):

    clear_old_audio()

    files = []

    chunk_size = 10

    for i in range(
        0,
        len(sentences),
        chunk_size
    ):

        chunk = " ".join(
            sentences[i:i + chunk_size]
        )

        filename = (
            f"audio/chunks/chunk_{i}.mp3"
        )

        tts = gTTS(
            text=chunk,
            lang=language,
            slow=slow
        )

        tts.save(filename)

        files.append(filename)

    return files