# AeroVision | UAV flight tracking and audio analysis

Joel Akanbi · Electrical Engineering · UNC Charlotte

AeroVision measures how a small Odyssey quadcopter moves across a camera frame and how the recorded sound changes during flight. I assembled the drone and recorded two indoor trials with a stationary iPhone.

## Try the dashboard

Download [index.html](index.html) and open it in Chrome or Edge. Expand **Flight analysis & comparison** and choose Flight 01 or Flight 02 to explore the recorded measurements. The original videos are private, so the sample data displays plots without video replay.

For synchronized playback, select **Open video** and choose a local H.264 video with a visible blue LED and sound. Play through once without seeking. Toggle **Smooth motion** to compare the raw trace with a five-sample moving average. Use **CSV** to export time, raw and filtered image coordinates, and peak frequency. Reloading clears new recordings from the session.

## Measurements

| Trial | Samples | Blue light detected | Coverage | Median peak |
| --- | ---: | ---: | ---: | ---: |
| 01 | 507 | 325 | 64.1% | 121 Hz |
| 02 | 491 | 491 | 100.0% | 305 Hz |

Flight 02 provided a more continuous optical signal. Coverage counts samples with enough blue light. Reflections can bias the estimated center even at 100% coverage. Neither trial establishes a sustained hover or a calibrated altitude.

## How it works

- **Vision.** Canvas samples a 400 × 225 frame. Pixels qualify when blue exceeds 155 and exceeds both red and green by more than 80. Squared blue excess weights the centroid. Coordinates use an 800 × 450 reference image. The graph shows displacement relative to the first detection.
- **Filtering.** A trailing mean averages up to five consecutive detections and resets at gaps. This reduces jitter and introduces lag. Positive vertical displacement means upward motion, while exported y coordinates increase downward.
- **Audio.** Each sample reports the strongest tone between 100 and 4000 Hz. The table uses the median of these peaks across the clip, including quiet periods. Background noise and harmonics prevent a direct conversion to motor RPM.
- **Sampling.** The embedded trials were processed offline at 30 samples/s with FFmpeg, NumPy and SciPy. Audio used 16 kHz mono, 2048-sample Hann windows and a 4096-point FFT. New videos use browser playback timing, Canvas and an 8192-point Web Audio analyser. Skipped playback frames can reduce the sample count. Compare absolute levels only under consistent recording and processing conditions.

## Privacy and testing

The standalone page processes files locally. The two original filenames and byte sizes select cached measurements, so retain unique names for other recordings. No original video or playable audio is bundled.

To reproduce a comparison, use the same camera position, lighting, audio settings and flight sequence. Check the box against the drone during takeoff and verify that a lost signal leaves a gap. Inspect the CSV for missing detections before calculating motion statistics.
