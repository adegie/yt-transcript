import sys
import argparse
from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(url: str, language: str = "en") -> str:
    video_id = url.split("v=")[1]
    transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=[language])
    return " ".join([segment.text for segment in transcript_list])

def main():
    parser = argparse.ArgumentParser(description='Fetch YouTube video transcript.')
    parser.add_argument('url', help='The URL of the YouTube video.')
    parser.add_argument('--language', default='en', help='The language of the transcript to fetch (default: en).')
    args = parser.parse_args()

    try:
        full_transcript = get_transcript(args.url, args.language)
        print(full_transcript)
    except Exception as e:
        print(f"Could not retrieve transcript: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()