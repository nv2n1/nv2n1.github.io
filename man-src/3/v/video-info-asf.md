---
title: "Video::Info::ASF(3)"
name: "video-info-asf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info-asf/"
description: "Video::Info::ASF – ASF files for attributes like:"
---

<p>Video::Info::ASF – ASF files for attributes like:</p>

<pre> -video codec
 -audio codec
 -frame height
 -frame width
 -frame count
</pre>
<p>and more!</p> <h2>SYNOPSIS</h2>
<pre><code>  use Video::Info::ASF;
  my $video;
  $video = Video::Info::ASF-&gt;new(-file=&gt;$filename);                          #like this
  $video-&gt;vcodec;                         #video codec
  $video-&gt;acodec;                         #audio codec
  ...</code></pre><h2>DESCRIPTION</h2>
<p>ASF stands for Advanced Systems Format, in case you were wondering. It used to stand for Active Streaming Format, but Microsoft decided to change it. This type of file is primarily used to store audio &amp; video data for local or streaming playback. It can also be embedded with commands (to launch a web browser, for instance), for an &quot;immersive&quot; experience. ASF is similar in structure to RIFF. (See RIFF::Info). The morbidly curious can find out more below in <i>REFERENCES</i>.</p> <h3>INHERITED METHODS</h3>
<p>Video::Info::ASF is a subclass of Video::Info, a wrapper module designed to meet your multimedia needs for many types of files. As such, not all methods available in Video::Info::ASF are documented here.</p>
<p>Video::Info::ASF has one constructor, <b>new()</b>. It is called as: <br/> -file =&gt; $filename, #your ASF file Returns a Video::Info::ASF object if the file was opened successfully.</p>
<p>The Video::Info::ASF object to parses the file by method <b>probe()</b>. This does a series of <b>sysread()</b>s on the file to figure out what the properties are.</p>
<p>Now, call one (or more) of the Video::Info methods to get the low-down on your file. See Video::Info.</p> <h3>CLASS SPECIFIC METHODS</h3>
<p><b>header()</b> : returns the header section of the ASF file.</p> <h2>BUGS</h2>
<p>Audio codec name mapping is incomplete. If you know the name that corresponds to an audio codec ID that I don't, tell me.</p>
<p>Some Video::Info methods are not honored, such as fps and vframes. I haven't been able to figure out how to extract this information from the ASF 1.0 spec. Any information would be appreciated.</p> <h2>AUTHOR</h2>
<pre> Copyright (c) 2002
 Aladdin Free Public License (see LICENSE for details)
 Allen Day &lt;allenday@ucla.edu&gt;
</pre> <h2>REFERENCES</h2>
<p>mplayer - movie player for linux: <br/> http://www.mplayerhq.hu/homepage/</p>
<p>Microsoft ASF: <br/> http://www.microsoft.com/windows/windowsmedia/WM7/format/asfspec11300e.asp</p> <h2>SEE ALSO</h2>
<pre> L&lt;perl&gt;
 L&lt;Video::Info&gt;
 L&lt;RIFF::Info&gt;
</pre>
