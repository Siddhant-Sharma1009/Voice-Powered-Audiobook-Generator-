import streamlit as st

from utils.book_fetcher import (
    search_book,
    get_book_text
)

from utils.tokenizer import (
    split_into_sentences
)

from utils.tts_generator import (
    generate_audio
)

from utils.audio_merger import (
    merge_audio
)

st.set_page_config(
    page_title="Voice Audiobook Generator",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 Voice-Powered Audiobook Generator")

st.write(
    "Convert public-domain books into downloadable MP3 audiobooks."
)

book_name = st.text_input(
    "Enter Book Name"
)

language_options = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr"
}

selected_language = st.selectbox(
    "Narration Language",
    list(language_options.keys())
)

language = language_options[
    selected_language
]

slow_voice = st.checkbox(
    "Slow Narration"
)

if st.button(
    "Generate Audiobook"
):

    with st.spinner(
        "Searching book..."
    ):

        book = search_book(book_name)

    if not book:

        st.error(
            "Book not found."
        )

        st.stop()

    st.success(
        "Book Found!"
    )

    st.subheader(
        book["title"]
    )

    authors = [
        author["name"]
        for author in book.get(
            "authors",
            []
        )
    ]

    st.write(
        f"**Author:** {', '.join(authors)}"
    )

    st.write(
        f"**Downloads:** {book.get('download_count', 0)}"
    )

    st.write(
        f"**Languages:** {', '.join(book.get('languages', []))}"
    )

    image_url = (
        book.get("formats", {})
        .get("image/jpeg")
    )

    if image_url:

        st.image(
            image_url,
            width=250
        )

    with st.spinner(
        "Downloading book..."
    ):

        text = get_book_text(book)

    if not text:

        st.warning(
            "Book download failed. Using demo text."
        )

        text = """
        Welcome to the audiobook generator.
        This is sample content.
        Python is amazing.
        Streamlit is powerful.
        """

    sentences = (
        split_into_sentences(text)
    )

    st.info(
        f"Total Sentences: {len(sentences)}"
    )

    sentences = sentences[:50]

    with st.spinner(
        "Generating speech..."
    ):

        files = generate_audio(
            sentences,
            language=language,
            slow=slow_voice
        )

    with st.spinner(
        "Merging audio..."
    ):

        audiobook = merge_audio(files)

    st.success(
        "Audiobook Generated!"
    )

    with open(
        audiobook,
        "rb"
    ) as f:

        audio_bytes = f.read()

    st.audio(
        audio_bytes,
        format="audio/mp3"
    )

    st.download_button(
        label="📥 Download Audiobook",
        data=audio_bytes,
        file_name="audiobook.mp3",
        mime="audio/mpeg"
    )