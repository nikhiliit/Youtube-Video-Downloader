# YouTube Downloader

A comprehensive command-line YouTube video downloader with quality selection, format options, and advanced features using yt-dlp.

## Features

- **Multiple Quality Options**: 360p, 480p, 720p, 1080p, and best available
- **Format Selection**: MP4, WebM, MKV, or automatic format detection
- **Audio Extraction**: Download audio-only as MP3
- **Progress Tracking**: Real-time download progress with percentage
- **Video Information**: Get video details without downloading
- **Format Listing**: List all available formats for a video
- **Flexible Output**: Customizable output directory

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

Or install via setup.py:
```bash
pip install .
```

## Usage

### Basic Usage
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Quality Selection
```bash
# Download in 1080p
python youtube_downloader.py "URL" -q 1080p

# Download in 720p
python youtube_downloader.py "URL" -q 720p

# Download best available quality
python youtube_downloader.py "URL" -q best
```

### Format Selection
```bash
# Download as MP4
python youtube_downloader.py "URL" -f mp4

# Download as WebM
python youtube_downloader.py "URL" -f webm

# Download as MKV
python youtube_downloader.py "URL" -f mkv
```

### Audio Only
```bash
# Download audio as MP3
python youtube_downloader.py "URL" -a
```

### Combined Options
```bash
# Download 720p MP4
python youtube_downloader.py "URL" -q 720p -f mp4

# Download to custom directory
python youtube_downloader.py "URL" -o /path/to/downloads
```

### Information Commands
```bash
# Show video information
python youtube_downloader.py "URL" -i

# List available formats
python youtube_downloader.py "URL" -l
```

## Command Line Options

```
positional arguments:
  url                   YouTube video URL

optional arguments:
  -h, --help           show this help message and exit
  -q QUALITY, --quality QUALITY
                       Video quality (default: best)
                       Choices: best, 1080p, 720p, 480p, 360p
  -f FORMAT, --format FORMAT
                       Output format (default: video)
                       Choices: video, mp4, webm, mkv
  -o OUTPUT, --output OUTPUT
                       Output directory (default: downloads)
  -a, --audio-only     Download audio only (MP3)
  -l, --list-formats   List available formats and exit
  -i, --info           Show video information and exit
```

## Examples

```bash
# Download Rick Astley video in 720p MP4
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -q 720p -f mp4

# Download audio only from a music video
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -a

# Get information about a video
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -i

# List all available formats
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -l
```

## Requirements

- Python 3.6+
- yt-dlp (automatically installed via requirements.txt)
- FFmpeg (for audio extraction, optional)

## Downloads

Downloaded videos are saved in the `downloads/` directory by default. You can specify a different directory using the `-o` option.

## Troubleshooting

- **ImportError**: Make sure yt-dlp is installed: `pip install yt-dlp`
- **FFmpeg not found**: Install FFmpeg for audio extraction features
- **Permission denied**: Check write permissions for output directory

## License

This project is for educational purposes. Please respect YouTube's Terms of Service and copyright laws.
