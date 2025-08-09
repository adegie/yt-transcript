
import sys
from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(url: str) -> str:
    video_id = url.split("v=")[1]
    transcript_list = YouTubeTranscriptApi().fetch(video_id)
    return " ".join([segment.text for segment in transcript_list])

def main():
    if len(sys.argv) != 2:
        print("Usage: python get_transcript.py <youtube_url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]

    try:
        full_transcript = get_transcript(url)
        print(full_transcript)
    except Exception as e:
        print(f"Could not retrieve transcript: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
