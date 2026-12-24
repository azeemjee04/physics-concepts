N=$(cat frames); Q=$(( (N+3)/4 )); : > l.txt
for k in 0 1 2 3; do e=$(( (k+1)*Q )); [ $e -gt $N ] && e=$N; echo "file p$k.mp4" >> l.txt; node render.js vid $((k*Q)) $e p$k.mp4 & done; wait
O=Why_Sun_Looks_Red_at_Sunset.mp4
ffmpeg -y -loglevel error -f concat -i l.txt -i voice.wav -c:v copy -af "loudnorm=I=-16:TP=-1.5,aresample=48000" -c:a aac -b:a 160k -shortest -movflags +faststart $O
ffprobe -v error -show_entries format=duration,size:stream=codec_name,nb_frames,duration -of compact $O
ffmpeg -y -loglevel error -i $O -vf "fps=1/8,scale=480:-1,tile=5x5" -frames:v 1 chk.jpg
echo FINISHED
