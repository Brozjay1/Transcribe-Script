# Audio Transcription Script

This is a python script that transcribe an audio file to text file

## How it works

The audio file is a recorded portuguese class during my masters in UFLA brasil.
I need to understand everything in the audio file, so I come up with this script to convert to txt file so any AI agent can explain to me easily in any language i will understand.
The script breaks the audio file into small chunks to understand easily and skip and part it does not understand.

## Chunk Processing

The chunks are break into 60 seconds each till last chunk

## Output

After that the script comply all chunks into into one file for readability for any AI agent.
The output is stored in a text file named `transcript.txt`.
