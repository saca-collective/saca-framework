from kokoro import KPipeline
import soundfile as sf

pipeline = KPipeline(lang_code='b')

text = "This is Kokoro running inside Docker on a Mac."

generator = pipeline(text)
audio, sr = next(generator)

sf.write("/output/output.wav", audio, sr)

print("Saved to /output/output.wav")