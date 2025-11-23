#!/usr/bin/env python3
"""
YouTube Video Downloader
A comprehensive YouTube video downloader with quality selection and format options
"""

import os
import sys
import argparse
from pathlib import Path

def get_video_info(url):
    """Get video information without downloading"""
    try:
        import yt_dlp

        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info
    except Exception as e:
        print(f"Error getting video info: {e}")
        return None

def list_formats(url):
    """List available formats for a video"""
    try:
        import yt_dlp

        ydl_opts = {
            'listformats': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.extract_info(url, download=False)
    except Exception as e:
        print(f"Error listing formats: {e}")

def download_video(url, output_path="downloads", quality="best", format_type="video", audio_only=False):
    """
    Download a YouTube video with specified quality and format

    Args:
        url (str): YouTube video URL
        output_path (str): Directory to save the video
        quality (str): Quality option ('best', '1080p', '720p', '480p', '360p')
        format_type (str): Format type ('video', 'mp4', 'webm', 'mkv')
        audio_only (bool): Download audio only
    """
    try:
        import yt_dlp

        # Create output directory if it doesn't exist
        os.makedirs(output_path, exist_ok=True)

        # Quality mapping
        quality_map = {
            'best': 'best',
            '1080p': 'best[height<=1080]',
            '720p': 'best[height<=720]',
            '480p': 'best[height<=480]',
            '360p': 'best[height<=360]',
        }

        # Format mapping
        format_map = {
            'video': quality_map.get(quality, 'best'),
            'mp4': f'{quality_map.get(quality, "best")}[ext=mp4]',
            'webm': f'{quality_map.get(quality, "best")}[ext=webm]',
            'mkv': f'{quality_map.get(quality, "best")}[ext=mkv]',
        }

        # Configure yt-dlp options
        if audio_only:
            ydl_opts = {
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'quiet': False,
                'no_warnings': False,
            }
        else:
            ydl_opts = {
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'format': format_map.get(format_type, quality_map.get(quality, 'best')),
                'quiet': False,
                'no_warnings': False,
            }

        # Add progress hooks
        def progress_hook(d):
            if d['status'] == 'downloading':
                downloaded = d.get('downloaded_bytes', 0)
                total = d.get('total_bytes', 0) or d.get('total_bytes_estimate', 0)
                if total > 0:
                    percent = (downloaded / total) * 100
                    print(".1f", end='', flush=True)
                else:
                    print(f"Downloaded: {downloaded} bytes", end='\r', flush=True)
            elif d['status'] == 'finished':
                print("\nDownload completed, now converting...")

        ydl_opts['progress_hooks'] = [progress_hook]

        # Download the video
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading: {url}")
            print(f"Quality: {quality}")
            print(f"Format: {'audio (MP3)' if audio_only else format_type}")
            print("-" * 50)

            ydl.download([url])
            print("\nDownload completed successfully!")

    except ImportError:
        print("Error: yt-dlp is not installed. Run: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error downloading video: {e}")

def main():
    parser = argparse.ArgumentParser(description='YouTube Video Downloader')
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('-q', '--quality', choices=['best', '1080p', '720p', '480p', '360p'],
                       default='best', help='Video quality (default: best)')
    parser.add_argument('-f', '--format', choices=['video', 'mp4', 'webm', 'mkv'],
                       default='video', help='Output format (default: video)')
    parser.add_argument('-o', '--output', default='downloads',
                       help='Output directory (default: downloads)')
    parser.add_argument('-a', '--audio-only', action='store_true',
                       help='Download audio only (MP3)')
    parser.add_argument('-l', '--list-formats', action='store_true',
                       help='List available formats and exit')
    parser.add_argument('-i', '--info', action='store_true',
                       help='Show video information and exit')

    args = parser.parse_args()

    if args.list_formats:
        print("Available formats for the video:")
        list_formats(args.url)
        return

    if args.info:
        print("Video information:")
        info = get_video_info(args.url)
        if info:
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration', 0)} seconds")
            print(f"Uploader: {info.get('uploader', 'Unknown')}")
            print(f"View count: {info.get('view_count', 0):,}")
        return

    download_video(
        url=args.url,
        output_path=args.output,
        quality=args.quality,
        format_type=args.format,
        audio_only=args.audio_only
    )

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("YouTube Video Downloader")
        print("========================")
        print()
        print("Usage examples:")
        print("  python youtube_downloader.py <URL>                    # Download best quality")
        print("  python youtube_downloader.py <URL> -q 1080p          # Download 1080p")
        print("  python youtube_downloader.py <URL> -q 720p -f mp4    # Download 720p MP4")
        print("  python youtube_downloader.py <URL> -a                 # Download audio only")
        print("  python youtube_downloader.py <URL> -l                 # List formats")
        print("  python youtube_downloader.py <URL> -i                 # Show video info")
        print()
        print("Use -h for full help")
        sys.exit(1)

    main()
