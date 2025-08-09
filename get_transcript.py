
import sys
from youtube_transcript_api import YouTubeTranscriptApi

def main():
    if len(sys.argv) != 2:
        print("Usage: python get_transcript.py <youtube_url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]

    try:
        video_id = url.split("v=")[1]
        transcript_list = YouTubeTranscriptApi().fetch(video_id)
        full_transcript = " ".join([segment.text for segment in transcript_list])
        print(full_transcript)
    except Exception as e:
        print(f"Could not retrieve transcript: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
