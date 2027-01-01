---
title: "fmfconv(1)"
name: "fmfconv"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmfconv/"
description: "fmfconv – Fuse Movie File converter"
---

<p>fmfconv – Fuse Movie File converter</p> <h2>SYNOPSIS</h2>
<pre><code>fmfconv [options] [infile [outfile [soundfile]]]</code></pre><h2>DESCRIPTION</h2>
<p>fmfconv is a Fuse Movie File converter. It can read .fmf files produced by Fuse ZX Spectrum emulator and write audio files, video files or sequences of images in a variety of popular formats. It can also stream data to external tools through a pipe, so you can get virtually any possible format (see EXAMPLES).</p>
<p>fmfconv has built-in support for AIFF, AU and WAV sound formats, PPM and SCR image formats, AVI and YUV4MPEG2 video formats. Supports PNG and JPEG/MJPEG formats internally if libpng and libjpeg are available respectively.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<p>-h <br/> --help</p>
<p>Give brief usage help, listing available options.</p>
<p>--info</p>
<p>Scan input file(s) and print information.</p>
<p>-i <i>filename</i> <br/> --input <i>filename</i></p>
<p>Input file.</p>
<p>-o <i>filename</i> <br/> --output <i>filename</i></p>
<p>Output file.</p>
<p>-y <br/> --overwrite</p>
<p>Force overwrite of existing output file(s).</p>
<p>-g <i>form</i> <br/> --progress <i>form</i></p>
<p>Show progress, where `form' is one of `%', `bar', `frame' or `time'. frame and time are similar to bar and show movie seconds or frame number as well.</p>
<p>-q <br/> --quiet</p>
<p>Decrease the verbosity level by one.</p>
<p>-v <br/> --verbose</p>
<p>Increase the verbosity level by one.</p>
<p>-V <br/> --version</p>
<p>Print the version number and exit.</p> <h3>Audio options:</h3>
<p>--aifc</p>
<p>Force AIFF-C output if sound format is AIFF.</p>
<p>-m <br/> --aiff</p>
<p>Save sound to Apple Computer audio (aiff/aiff-c) file.</p>
<p>-u <br/> --au</p>
<p>Save sound to Sun Audio (au) file.</p>
<p>--mono</p>
<p>Convert sound to mono (by default sound is converted to stereo).</p>
<p>--raw-sound</p>
<p>Do not convert sound to 16-bit signed PCM and STEREO or MONO. This is an advanced option. If stereo/mono or audio encoding change through `fmf' file, your sound will be crappy.</p>
<p>-s <i>filename</i> <br/> --sound <i>filename</i></p>
<p>Output sound file.</p>
<p>--sound-only</p>
<p>Process only the sound from an `fmf' file.</p>
<p>-E <i>rate</i> <br/> --srate <i>rate</i></p>
<p>Resample audio to `rate' sampling rate where `rate' is `cd' for 44100 Hz or `dat' for 48000 Hz or a number (`cd' and `dat' set `stereo' as well).</p>
<p>-w <br/> --wav</p>
<p>Save sound to Waveform Audio (wav) file.</p> <h3>Video/image options:</h3>
<p>--avi</p>
<p>Save video as AVI format with built-in AVI encoder. If fmfconv supports jpeg files, encode video as M-JPEG and audio as S16_LE PCM. If output is not a file (stdout or redirected) then fmfconv encode video as uncompressed BGR24 DIB frames (see --avi-mjpeg and --avi-uncompr).</p>
<p>-f <i>timing</i> <br/> --frate <i>timing</i></p>
<p>Set output frame rate. `timing' is `pal', `ntsc', `movie' or a number with maximum 3 digit after decimal point, or a #/# (e.g.: -f 29.97 or -f 30000/1001).
<br/>
For video output formats (AVI/MJPEG/YUV4MPEG2) fmfconv set frame rate to 25 fps (PAL timing). If you want to keep the original frame rate use `raw' timing.</p>
<p>-C <i>cut</i> <br/> --out-cut <i>cut</i></p>
<p>Leave out the comma delimited `cut' ranges e.g.: 100-200,300,500,1:11-2:22 cut the frames 100–200, 300, 500 and frames from 1 min 11 sec to 2 min 22 sec (in the given timing see: -f/--frate).</p>
<p>-P <br/> --ppm</p>
<p>Save video as PPM screenshots.</p>
<p>-S <br/> --scr</p>
<p>Save video as SCR screenshots.</p>
<p>-Y <br/> --yuv</p>
<p>Save video as yuv4mpeg2.</p>
<p>--yuv-format <i>frm</i></p>
<p>Set yuv4mpeg2 file frame format to `frm', where `frm' is one of `444', `422', `420j', `420m', `420' or `410'.</p> <h3>The following options are available when PNG files are supported:</h3>
<p>--greyscale</p>
<p>Save greyscale images.</p>
<p>-G <br/> --png</p>
<p>Save video frames as PNG screenshots.</p>
<p>--png-compress <i>level</i></p>
<p>Set compression level from a range 0–9, or `none', `fast', `best'.</p>
<p>--progressive</p>
<p>Save progressive (interlaced) PNG files.</p> <h3>The following options are available when JPEG files are supported:</h3>
<p>--avi-mjpeg</p>
<p>Force the use of M-JPEG AVI frames (lossy).</p>
<p>--avi-uncompr</p>
<p>Force the use of uncompressed BGR24 AVI frames. This format does not produce compression artifacts but the file size is bigger. It is a good choice if you want to process the video with an external tool.</p>
<p>--greyscale</p>
<p>Save greyscale images or convert video frames.</p>
<p>-J <br/> --jpeg</p>
<p>Save video frames as JPEG screenshots.</p>
<p>--jpeg-fast</p>
<p>Use faster, less accurate integer method for DCT compression.</p>
<p>--jpeg-float</p>
<p>Use floating-point method for DCT compression.</p>
<p>--jpeg-optimize</p>
<p>Compute optimal Huffman coding tables for the image.</p>
<p>-Q <br/> --jpeg-quality <i>q</i></p>
<p>Set jpeg quality from a range 0–100.</p>
<p>--jpeg-smooth <i>factor</i></p>
<p>Set jpeg smoothing factor from a range 0–100.</p>
<p>-M <br/> --mjpeg</p>
<p>Save video as raw M-JPEG file (abbreviated JPEG stream).</p>
<p>--progressive</p>
<p>Save progressive (interlaced) JPEG files.</p> <h2>EXAMPLES</h2>
<p>Some of the following examples use <i><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></i>(1) as an external tool for doing the final conversion. In some distributions <i>avconv</i>(1) is available, which accepts the same parameters.</p>
<p>Convert FMF to AVI:</p>
 <pre>fmfconv input.fmf output.avi
</pre> <p>Convert FMF to a mpeg video with quality equivalent to YouTube:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -vf scale=480:360 -r 25
        -codec:v h264 -codec:a aac -f mp4 -b:a 128k
        -b:v 600k -pix_fmt yuv420p -strict -2 output.mp4
</pre> <p>Convert FMF to compact lossless 720p:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -vf palettegen palette.png
fmfconv --raw-sound input.fmf | ffmpeg -i - -i palette.png
        -filter_complex
        &quot;scale=960:720:flags=neighbor [x]; [x][1:v] paletteuse&quot;
        -c:a flac -c:v zmbv -compression_level:a 12 output.mkv
</pre> <p>Convert FMF to compact lossless 1080p:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -vf palettegen palette.png
fmfconv --raw-sound input.fmf | ffmpeg -i - -i palette.png
        -filter_complex
        &quot;crop=288:216,scale=1440:1080:flags=neighbor
              [x]; [x][1:v] paletteuse&quot;
        -c:a flac -c:v zmbv -compression_level:a 12 output.mkv
</pre> <p>Convert FMF to a DVD video format:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -aspect 4:3 -target pal-dvd
        output.vob
</pre> <p>Convert FMF to SVCD video format:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -aspect 4:3 -target pal-svcd
        output.mpg
</pre> <p>Convert FMF to iPod video format:</p>
 <pre>fmfconv input.fmf | ffmpeg -i - -vf scale=320:240 -r 30
        -codec:v h264 -codec:a aac -f ipod -ar 44100 -b:a 128k
        -b:v 256k -pix_fmt yuv420p -strict -2 output.m4v
</pre> <p>Convert FMF to animated GIF (25 fps) using ImageMagick:</p>
 <pre>fmfconv -f 25 input.fmf tmp.png
convert -delay 4 -loop 0 -layers removeDups -layers Optimize
        tmp*.png output.gif
</pre> <p>Extract audio (mono) from a FMF file:</p>
 <pre>fmfconv --sound-only --mono input.fmf output.wav
</pre> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i>avconv</i>(1), <i><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></i>(1), <i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/1-imagemagick/">imagemagick</a></i>(1).</p>
<p>The Fuse Movie File specification, at <br/> <i>http://sourceforge.net/p/fuse-emulator/wiki/FMF%20File%20Format/</i>.</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Gergely Szasz.</p>
