---
title: "Video::Info::RIFF(3)"
name: "video-info-riff"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info-riff/"
description: "Video::Info::RIFF – Probe DivX and AVI files for attributes like:"
---

<p>Video::Info::RIFF – Probe DivX and AVI files for attributes like:</p>

<pre> -video codec
 -audio codec
 -frame height
 -frame width
 -frame count
</pre>
<p>and more!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Video::Info::RIFF;
  my $video;
  $video = Video::Info::RIFF-&gt;new(-file=&gt;$filename);                          #like this
  $video = Video::Info::RIFF-&gt;new(-file=&gt;$filename,-headersize=&gt;$headersize); #or this
  $video-&gt;vcodec;                         #video codec
  $video-&gt;acodec;                         #audio codec
  ...</code></pre><h2>DESCRIPTION</h2>
<p>RIFF stands for Resource Interchange File Format, in case you were wondering. The morbidly curious can find out more below in <i>REFERENCES</i>.</p> <h3>METHODS</h3>
<p>Video::Info::RIFF has one constructor, <b>new()</b>. It is called as: <br/> -file =&gt; $filename, #your RIFF file <br/> -headersize =&gt; $headersize #optional RIFF header size to parse Returns a Video::Info::RIFF object if the file was opened successfully.</p>
<p>The Video::Info::RIFF object to parses the file by method <b>probe()</b>. This does a series of <b>sysread()</b>s on the file to figure out what the properties are.</p>
<p>Now, call one (or more) of these methods to get the low-down on your file:</p>

<pre> method              returns
 ---------------------------------------------------
 achans()            number of audio channels
 acodec()            audio codec
 acodecraw()         audio codec numeric ID
 arate()             audio bitrate
 afrequency()        sampling rate of audio streams, in Hertz
 astreams()          number of audio streams
 filename()          path file used to create object
 filesize()          size in bytes of filename()
 expectedsize()      expected size in bytes of filename(),
                     according to the RIFF header
 fourcc()            RIFF Four Character Code
 fps()               frames/second
 height()            frame height in pixels
 probe()             try to determine filetype
 scale()             video bitrate
 type()              type of file data.  RIFF or AVI
 vcodec()            video codec
 vframes()           number of frames
 vrate()             video bitrate
 vstreams()          number of video streams
 width()             frame width in pixels
</pre> <h2>BUGS</h2>
<p>The default <b>header_size()</b> (10K) may not be large enough to successfully extract the video/audio attributes for all RIFF files. If this module fails you, increase the RIFF header size. If it still fails, let me know.</p>
<p>Audio codec name mapping is incomplete. If you know the name that corresponds to an audio codec ID that I don't, tell me.</p> <h2>AUTHOR</h2>
<pre> Copyright (c) 2002
 Aladdin Free Public License (see LICENSE for details)
 Allen Day &lt;allenday@ucla.edu&gt;
</pre> <h2>REFERENCES</h2>
<p>Transcode, a linux video stream processing tool: <br/> http://www.theorie.physik.uni-goettingen.de/~ostreich/transcode/</p>
<p>Microsoft RIFF: <br/> http://www.oreilly.com/centers/gff/formats/micriff/</p>
