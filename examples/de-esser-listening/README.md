# Which hiss changed most?

[Play the 13.5-second listening test (MP4, 366 KiB)](https://video.hannes-software.com/lessons/vocal-forge/listen-for-the-ess-04f99db44551.mp4). Listen for three short hisses over a repeating note. Keep your listening volume steady. A has the de-esser off, B has it on. The pair plays twice.

The middle hiss starts out louder. In B it loses much of its edge, but the pitch underneath stays nearly level. A synthetic signal makes this easy to check. The same three low harmonics play under every hiss, and only the level of the high burst changes between notes.

## Try it in your DAW

1. Save [make_signal.py](./make_signal.py) and run `python3 make_signal.py` in an empty folder. It writes `three-bursts.wav`, a three-second, 48 kHz, 16-bit mono recording. Python's standard library is enough.
2. Feed the file equally to the left and right inputs of a stereo effects track at unity gain. Disable normalization, fades and other processing. Export one pass with every effect module off.
3. Enable just the split-band de-esser. In Vocal Forge 0.1.1 we used 6.4 kHz, Q 1.4, a −34 dB threshold and 16 dB range. Leave the input and output levels where they were and export the same time range.
4. Switch between the two exports. The loudest hiss should tell you when the processor catches a peak. Then listen to the pitch *under* that hiss. As a second experiment, try a full-band de-esser and listen for the note dipping along with the hiss.

## What we measured

Ardour 9 rendered both passes with the Vocal Forge 0.1.1 Linux VST3. With all modules off, the render matched the input sample for sample. The table gives the change in band power when the de-esser was enabled. Times are relative to the start of the three-second WAV.

| Window | Low harmonics, 180–1,300 Hz | Hiss, 5,900–6,900 Hz |
| --- | ---: | ---: |
| First burst, 0.43–0.58 s | −0.003 dB | −2.57 dB |
| Middle burst, 1.43–1.58 s | −0.006 dB | −13.25 dB |
| Last burst, 2.43–2.58 s | −0.003 dB | −2.57 dB |

To check the numbers, apply a Hann window to the same 7,200 samples of each export, sum squared FFT magnitudes over each band, then take 10 × log₁₀(processed power / control power). The table uses the original DAW exports. The film applies one shared gain to both passes before encoding.

For an actual vocal take, sweep the detection frequency to find the consonant you want to catch. [Vocal Forge guide to setting the de-esser](https://hannes-software.com/vocal-forge/help/pitch-tune-deesser-and-opto-compression/).
