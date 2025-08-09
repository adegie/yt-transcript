
from fastmcp import FastMCP
from youtube_transcript_api import YouTubeTranscriptApi
from get_transcript import get_transcript

mcp = FastMCP("YouTube Transcript Server")

@mcp.tool
def ge_transcript_tool(url: str) -> str:
    """
    Retrieves the transcript for a given YouTube video URL.

    Args:
        url: The URL of the YouTube video.

    Returns:
        The full transcript of the video as a single string.
    """
    try:
        full_transcript = get_transcript(url)
        return full_transcript
    except Exception as e:
        return f"Could not retrieve transcript: {e}"

if __name__ == "__main__":
    mcp.run()
