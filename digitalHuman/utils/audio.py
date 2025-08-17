# -*- coding: utf-8 -*-
'''
@File    :   audio.py
@Author  :   一力辉
'''


from io import BytesIO
# Temporarily disabled due to Python 3.13 audioop compatibility issue
# from pydub import AudioSegment

__all__ = ["mp3ToWav", "wavToMp3"]

def mp3ToWav(mp3Bytes: bytes) -> bytes:
    # Temporarily disabled - return input as-is
    print("Warning: Audio conversion disabled due to Python 3.13 compatibility")
    return mp3Bytes
    # mp3Data = BytesIO(mp3Bytes)
    # audio = AudioSegment.from_mp3(mp3Data)
    # wavData = BytesIO()
    # audio.export(wavData, format="wav")
    # wavBytes = wavData.getvalue()
    # return wavBytes

def wavToMp3(wavBytes: bytes) -> bytes:
    # Temporarily disabled - return input as-is
    print("Warning: Audio conversion disabled due to Python 3.13 compatibility")
    return wavBytes
    # wavData = BytesIO(wavBytes)
    # audio = AudioSegment.from_wav(wavData)
    # mp3Data = BytesIO()
    # audio.export(mp3Data, format="mp3")
    # mp3Bytes = mp3Data.getvalue()
    # return mp3Bytes