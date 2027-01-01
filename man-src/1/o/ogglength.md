---
title: "oggLength(1)"
name: "ogglength"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogglength/"
description: "oggLength – gives the length of an ogg video/audio file"
---

<p>oggLength – gives the length of an ogg video/audio file</p> <h2>SYNOPSIS</h2>
<pre><code>oggLength [options] inputfile.ogv</code></pre><h2>DESCRIPTION</h2>
<p><b>oggLength</b> analyses an ogg audio/video file and gives the duration of a file. If there is more than one stream available, the end time position of the longest stream is printed. The return value is given by milliseconds.</p>
<p><b>oggLength</b> does not care for skeleton information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>prints out the length of the vorbis stream.  </dd> 
<dt>-t</dt> 
<dd>prints out the length of the theora stream.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
