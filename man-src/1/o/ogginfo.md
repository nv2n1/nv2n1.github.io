---

title: "ogginfo(1)"
name: "ogginfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogginfo/"
description: "ogginfo – gives information about Ogg files, and does extensive validity checking"
---

<p>ogginfo – gives information about Ogg files, and does extensive validity checking</p>
 <h2>SYNOPSIS</h2>
<pre><code>ogginfo [ -q ] [ -v ] [ -h ]
    file1.ogg ... fileN.ogg</code></pre><h2>DESCRIPTION</h2>
<p><b>ogginfo</b> reads one or more Ogg files and prints information about stream contents (including chained and/or multiplexed streams) to standard output. It will detect (but not correct) a wide range of common defects, with many additional checks specifically for Ogg Vorbis streams.</p>
<p>For all stream types <b>ogginfo</b> will print the filename being processed, the stream serial numbers, and various common error conditions.</p>
<p>For <b>Vorbis</b> streams, information including the version used for encoding, the sample rate and number of channels, the bitrate and playback length, and the contents of the comment header are printed.</p>
<p>Similarly, for <b>Theora</b> streams, basic information about the video is provided, including frame rate, aspect ratio, bitrate, length, and the comment header.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show a help and usage message.</dd> 
<dt>-q</dt> 
<dd>Quiet mode. This may be specified multiple times. Doing so once will remove the detailed informative messages, twice will remove warnings as well.</dd> 
<dt>-v</dt> 
<dd>Verbose mode. At the current time, this does not do anything.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Michael Smith &lt;msmith@xiph.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vorbiscomment/">vorbiscomment</a></b>(1), <b><a href="/docs/linux/man/1-ogg123/">ogg123</a></b>(1), <b><a href="/docs/linux/man/1-oggdec/">oggdec</a></b>(1), <b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1)</p>
