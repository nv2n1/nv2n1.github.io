---
title: "Video::Info(3)"
name: "video-info"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info/"
description: "Video::Info – Retrieve video properties such as: height width codec fps"
---

<p>Video::Info – Retrieve video properties such as: <br/> height <br/> width <br/> codec <br/> fps</p> <h2>SYNOPSIS</h2>
<pre><code>  use Video::Info;
  my $info = Video::Info-&gt;new(-file=&gt;'my.mpg');
  $info-&gt;fps();
  $info-&gt;aspect();
  ## ... see methods below</code></pre><h2>DESCRIPTION</h2>
<p>Video::Info is a factory class for working with video files. When you create a new Video::Info object (see methods), something like this will happen: <br/> 1) open file, determine type. See Video::Info::Magic. <br/> 2) attempt to create object of appropriate class <br/> (ie, MPEG::Info for MPEG files, RIFF::Info for AVI <br/> files). <br/> 3) Probe the file for various attributes <br/> 4) return the created object, or a Video::Info object <br/> if the appropriate class is unavailable.</p>
<p>Currently, Video::Info can create objects for the following filetypes:</p>

<pre>  Module                 Filetype
  -------------------------------------------------
  Video::Info::ASF              ASF
  MP3::Info              MPEG Layer 2, MPEG Layer 3
  Video::Info::MPEG      MPEG1, MPEG2, MPEG 2.5
  Video::Info::RIFF      AVI, DivX
  Video::Info::Quicktime MOV, MOOV, MDAT, QT
</pre>
<p>And support is planned for:</p>

<pre>  Module                 Filetype
  -------------------------------------------------
  Video::Info::Real      RealNetworks formats
</pre> <h2>METHODS</h2> <h3>CONSTRUCTORS AND FRIENDS</h3>
<p><b>new()</b>: Constructor for a Video::Info object. <b>new()</b> is called with the following arguments:</p>

<pre>  Argument    Default    Description
  ------------------------------------------------------------
  -file       none        path/to/file to create an object for
  -headersize 10240       how many bytes of -file should be
                          sysread() to determine attributes?
</pre>
<p><b>probe()</b>: The core of each of the manufactured modules (with the exception of MP3::Info, which we manufacture only as courtesy), is in the <b>probe()</b> method. <b>probe()</b> does a (series of) <b>sysread()</b> to determine various attributes of the file. You don't need to call <b>probe()</b> yourself, it is done for you by the constructor, <b>new()</b>.</p> <h3>METHODS</h3>
<p>These methods should be available for all manufactured classes (except MP3::Info):</p> <h3>Audio Methods</h3>
<dl> 
<dt><b>achans()</b></dt> 
<dd>Number of audio channels. 0 for no sound, 1 for mono,2 for stereo. A higher value is possible, in principle.</dd> 
<dt><b>acodec()</b></dt> 
<dd>Name of the audio codec.</dd> 
<dt><b>arate()</b></dt> 
<dd>bits/second dedicated to an audio stream.</dd> 
<dt><b>astreams()</b></dt> 
<dd>Number of audio streams. This is often &gt;1 for files with multiple audio tracks (usually in different languages).</dd> 
<dt><b>afrequency()</b></dt> 
<dd>Sampling rate of the audio stream, in Hertz.</dd>
</dl> <h3>Video Methods</h3>
<dl> 
<dt><b>vcodec()</b></dt> 
<dd>Name of the video codec.</dd> 
<dt><b>vframes()</b></dt> 
<dd>Number of video frames.</dd> 
<dt><b>vrate()</b></dt> 
<dd>average bits/second dedicated to a video stream.</dd> 
<dt><b>vstreams()</b></dt> 
<dd>Number of video streams. 0 for audio only. This may be &gt;1 for multi-angle video and the like, but I haven't seen it yet.</dd> 
<dt><b>fps()</b></dt> 
<dd>How many frames/second are displayed.</dd> 
<dt><b>width()</b></dt> 
<dd>video frame width, in pixels.</dd> 
<dt><b>height()</b></dt> 
<dd>video frame height, in pixels.</dd>
</dl> <h3>Other Methods</h3>
<dl> 
<dt><b>filename()</b></dt> 
<dd>path to the file used to create the video object</dd> 
<dt><b>filesize()</b></dt> 
<dd>size in bytes of <b>filename()</b></dd> 
<dt><b>type()</b></dt> 
<dd>file type (RIFF, ASF, etc).</dd> 
<dt><b>duration()</b></dt> 
<dd>file length in seconds</dd> 
<dt><b>minutes()</b></dt> 
<dd>file length in minutes, rounded down</dd> 
<dt><b>MMSS()</b></dt> 
<dd>file length in minutes + seconds, in the format MM:SS</dd> 
<dt><b>geometry()</b></dt> 
<dd>Ben?</dd> 
<dt><b>title()</b></dt> 
<dd>Title of the file content. Not the filename.</dd> 
<dt><b>author()</b></dt> 
<dd>Author of the file content.</dd> 
<dt><b>copyright()</b></dt> 
<dd>Copyright, if any.</dd> 
<dt><b>description()</b></dt> 
<dd>Freetext description of the content.</dd> 
<dt><b>rating()</b></dt> 
<dd>This is for an MPAA rating (PG, G, etc).</dd> 
<dt><b>packets()</b></dt> 
<dd>Number of data packets in the file.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Copyright (c) 2002
 Aladdin Free Public License (see LICENSE for details)
 Allen Day, &lt;allenday@ucla.edu&gt;
 Benjamin R. Ginter &lt;bginter@asicommunications.com&gt;
</pre> <h2>SEE ALSO</h2>
<p>Video::Info::Magic Video::Info::ASF Video::Info::MPEG Video::Info::Quicktime Video::Info::RIFF</p>
