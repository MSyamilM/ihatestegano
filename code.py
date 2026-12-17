import soundfile, sys, argparse

parser = argparse.ArgumentParser()
parser.add_argument("filename")
args = parser.parse_args()

audio, sr = soundfile.read(args.filename)

if audio.ndim == 1:
    print("This is a Mono Audio!")
    sys.exit(0)
elif audio.ndim == 2:
    print("This is a Stereo Audio!")
    L = audio[:, 0]
    R = audio[:, 1]

    signals = {
        "left": L,
        "right": R,
        "mid": (L + R) / 2,
        "side": (L - R) / 2,
    }

    for name, signal in signals.items():
        soundfile.write(f"{name}_{args.filename}.wav", signal, sr)
        print(f"{name}_{args.filename}.wav has been created!")
