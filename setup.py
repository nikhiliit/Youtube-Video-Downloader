#!/usr/bin/env python3
"""
Setup script for YouTube Downloader
"""

from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="youtube-downloader",
    version="1.0.0",
    description="A simple YouTube video downloader using yt-dlp",
    author="Nikhil Sharma",
    packages=find_packages(),
    install_requires=requirements,
    entry_points={
        'console_scripts': [
            'youtube-downloader=youtube_downloader:main',
        ],
    },
)
