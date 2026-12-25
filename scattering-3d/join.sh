# join scenes with short cross-fades
cd final; n=$(ls ??.mp4 | wc -l); [ $n = 17 ] || { echo "only $n scenes"; exit 1; }
in=""; fc=""; off=0; prev="[0:v]"; i=0
for f in ??.mp4; do in="$in -i $f"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
 if [ $i -gt 0 ]; then off=$(python3 -c "print(round($off-0.4,3))"); fc="$fc$prev[$i:v]xfade=transition=fade:duration=0.4:offset=$off[x$i];"; prev="[x$i]"; fi
 off=$(python3 -c "print(round($off+$d,3))"); i=$((i+1)); done
ffmpeg -y -v error $in -filter_complex "${fc%;}" -map "$prev" -r 24 -c:v libx264 -preset veryfast -crf 23 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -movflags +faststart ../Scattering_of_Light_3D_Film.mp4
ffprobe -v error -show_entries format=duration,size:stream=width,height -of default=nw=1 ../Scattering_of_Light_3D_Film.mp4
