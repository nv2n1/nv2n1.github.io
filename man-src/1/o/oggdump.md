---
title: "oggDump(1)"
name: "oggdump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggdump/"
description: "oggDump – prints out information of ogg video files (.ogv, .ogg or oga)"
---

<p>oggDump – prints out information of ogg video files (.ogv, .ogg or oga)</p> <h2>SYNOPSIS</h2>
<pre><code>oggDump [options] file.ogv</code></pre><h2>DESCRIPTION</h2>
<p><b>OggDump</b> gives detailed information about an ogg video file and prints these information with a given detail level.</p>
<p>Ogg files consist of a number of streams (video and audio). From the Ogg-container perspective, the streams are divided into pages. These pages usually have nearly the same size. The pages can be printed out with the -g option.</p>
<p>From the stream perspective, every stream consists of packets. These packets carry a bunch of compressed audio samples in case of a vorbis stream or one video frame in case of a theora video stream. These packets could be of variable length and are places into the ogg pages. To toString the packets, use the -p option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-g</dt> 
<dd>Dumps the stream pages of the file.  </dd> 
<dt>-p</dt> 
<dd>Dumps the stream packets.  </dd> 
<dt>-l</dt> 
<dd><b>&lt;level&gt;.</b> Set the dump level (1-5). Default is 5, which means all information are printed.  </dd> 
<dt>-s</dt> 
<dd>Prompt for the stream that should be dumped. All other streams are ignored and will not be printed.  </dd> 
<dt>-o</dt> 
<dd><b>&lt;file&gt;</b> Write the dump information to a file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode^</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
