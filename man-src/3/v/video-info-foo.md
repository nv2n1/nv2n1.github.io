---
title: "Video::Info::FOO(3)"
name: "video-info-foo"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info-foo/"
description: "Video::Info::FOO – what is it useful for? an example list:"
---

<p>Video::Info::FOO – what is it useful for? an example list:</p>

<pre> -video codec
 -audio codec
 -frame height
 -frame width
 -frame count
</pre>
<p>and more!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Video::Info::FOO;
  my $video;
  $video-&gt;vcodec;                         #video codec
  $video-&gt;acodec;                         #audio codec
  ...</code></pre><h2>DESCRIPTION</h2>
<p>What does the module do? What are it's limitations? Is it built on top of other code? If so, what are the details and where can I get it?</p> <h3>METHODS</h3>
<p>Video::Info::FOO has one constructor, <b>new()</b>. It is called as: <br/> -file =&gt; $filename, #your RIFF file <br/> -headersize =&gt; $headersize #optional RIFF header size to parse Returns a Video::Info::FOO object if the file was opened successfully.</p>
<p>The Video::Info::FOO object to parses the file by method <b>probe()</b>. This does a series of <b>sysread()</b>s on the file to figure out what the properties are.</p>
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
 ...                 ...
 and_so_on()         ...
</pre> <h2>BUGS</h2>
<p>Audio codec name mapping is incomplete. If you know the name that corresponds to an audio codec ID that I don't, tell the Video::Info::Magic author, Allen Day &lt;allenday@ucla.edu&gt;.</p> <h2>AUTHOR</h2>
<pre> Copyright (c) 2002
 Aladdin Free Public License (see LICENSE for details)
 Your Name &lt;your.name@email.address&gt;
</pre> <h2>REFERENCES</h2>
<pre> List any references that were used to write Video::Info::FOO,
 preferably with URLs.
</pre>
