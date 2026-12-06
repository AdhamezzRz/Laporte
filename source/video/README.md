# Soft edit — engagement tray video

Source: client clip IMG_0499.MP4 (720x1280 HEVC, 34 s, no audio).

1. Stabilize (vid.stab, two-pass):
   ffmpeg -i IMG_0499.MP4 -vf "vidstabdetect=shakiness=6:accuracy=15:result=tr.trf" -f null -
   ffmpeg -i IMG_0499.MP4 -vf "vidstabtransform=input=tr.trf:smoothing=24:optzoom=1:zoomspeed=0.2:interpol=bicubic" -crf 12 stab.mp4
2. Grade + upscale to 1080x1920 with `grade_filter.txt` (light denoise, neutral/cool balance, soft highlight bloom, gentle vignette, fine grain).
3. Cut 8 shots (0–2.4, 3–5.7, 6.3–8.7, 9.2–11.2, 12.9–15.3, 16–19.7, 20–22.5, 30.3–34.3 s), 0.7 s dissolves, 0.6 s fade-in.
4. Outro: layers from `source/v2/outro.py` (logo rises in, "We deliver happiness", @a.la.porte), 0.9 s dissolve, fade out.
5. Export H.264 High, 1080x1920, 30 fps, silent AAC track.
