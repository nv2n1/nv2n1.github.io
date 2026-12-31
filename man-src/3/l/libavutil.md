---

title: "libavutil(3)"
name: "libavutil"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libavutil/"
description: "libavutil – multimedia-biased utility library"
---

<p>libavutil – multimedia-biased utility library</p> <h2>DESCRIPTION</h2>
<p>The libavutil library is a utility library to aid portable multimedia programming. It contains safe portable string functions, random number generators, data structures, additional mathematics functions, cryptography and multimedia related functionality (like enumerations for pixel and sample formats). It is not a library for code needed by both libavcodec and libavformat.</p>
<p>The goals for this library is to be:</p>
<dl> 
<dt><b>Modular</b></dt> 
<dd>It should have few interdependencies and the possibility of disabling individual parts during <b>./configure</b>.</dd> 
<dt><b>Small</b></dt> 
<dd>Both sources and objects should be small.</dd> 
<dt><b>Efficient</b></dt> 
<dd>It should have low CPU and memory usage.</dd> 
<dt><b>Useful</b></dt> 
<dd>It should avoid useless features that almost no one needs.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
