---

title: "libswscale(3)"
name: "libswscale"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libswscale/"
description: "libswscale – video scaling and pixel format conversion library"
---

<p>libswscale – video scaling and pixel format conversion library</p> <h2>DESCRIPTION</h2>
<p>The libswscale library performs highly optimized image scaling and colorspace and pixel format conversion operations.</p>
<p>Specifically, this library performs the following conversions:</p>
<ul> <li><i>Rescaling</i>: is the process of changing the video size. Several rescaling options and algorithms are available. This is usually a lossy process.</li> <li><i>Pixel format conversion</i>: is the process of converting the image format and colorspace of the image, for example from planar YUV420P to RGB24 packed. It also handles packing conversion, that is converts from packed layout (all pixels belonging to distinct planes interleaved in the same buffer), to planar layout (all samples belonging to the same plane stored in a dedicated buffer or &quot;plane&quot;). <p>This is usually a lossy process in case the source and destination colorspaces differ.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-scaler/">ffmpeg-scaler</a></b>(1), <b><a href="/docs/linux/man/3-libavutil/">libavutil</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
