Image to ASCII

A simple Python script that converts an image into ASCII art. Built by following a YouTube tutorial.

Requirements
Python 3
Pillow
bash
pip install pillow
Usage
bash
python ImageToAscii.py

You'll be prompted for:

Image path – the image to convert (e.g. photo.jpg)
Output width – width in characters (press Enter for the default of 100)

The ASCII art is printed to the terminal and saved to ascii_output.txt.

How it works
Resizes the image to the chosen width, adjusting height for terminal character proportions
Converts it to grayscale
Maps each pixel's brightness to a character from @#S%?*+;:,. (dark to light)
