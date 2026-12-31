---

title: "libswresample(3)"
name: "libswresample"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libswresample/"
description: "libswresample – audio resampling library"
---

<p>libswresample – audio resampling library</p> <h2>DESCRIPTION</h2>
<p>The libswresample library performs highly optimized audio resampling, rematrixing and sample format conversion operations.</p>
<p>Specifically, this library performs the following conversions:</p>
<ul> <li><i>Resampling</i>: is the process of changing the audio rate, for example from a high sample rate of 44100Hz to 8000Hz. Audio conversion from high to low sample rate is a lossy process. Several resampling options and algorithms are available.</li> <li><i>Format conversion</i>: is the process of converting the type of samples, for example from 16-bit signed samples to unsigned 8-bit or float samples. It also handles packing conversion, when passing from packed layout (all samples belonging to distinct channels interleaved in the same buffer), to planar layout (all samples belonging to the same channel stored in a dedicated buffer or &quot;plane&quot;).</li> <li><i>Rematrixing</i>: is the process of changing the channel layout, for example from stereo to mono. When the input channels cannot be mapped to the output streams, the process is lossy, since it involves different gain factors and mixing.</li>
</ul>
<p>Various other audio conversions (e.g. stretching and padding) are enabled through dedicated options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-resampler/">ffmpeg-resampler</a></b>(1), <b><a href="/docs/linux/man/3-libavutil/">libavutil</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
