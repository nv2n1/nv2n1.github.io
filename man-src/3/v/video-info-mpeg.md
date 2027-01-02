---
title: "Video::Info::MPEG(3)"
name: "video-info-mpeg"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info-mpeg/"
description: "Video::Info::MPEG – Basic MPEG bitstream attribute parser."
---

<p>Video::Info::MPEG – Basic MPEG bitstream attribute parser.</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Video::Info::MPEG;
  my $video = Video::Info::MPEG-&gt;new( -file =&gt; $filename );
  $video-&gt;probe();
  print $file-&gt;type;          ## MPEG
  ## Audio information
  print $file-&gt;acodec;        ## MPEG Layer 1/2
  print $file-&gt;acodecraw;     ## 80
  print $file-&gt;achans;        ## 1
  print $file-&gt;arate;         ## 128000 (bits/sec)
  print $file-&gt;astreams       ## 1
  ## Video information
  printf "%0.2f", $file-&gt;fps  ## 29.97
  print $file-&gt;height         ## 240
  print $file-&gt;width          ## 352
  print $file-&gt;vstreams       ## 1
  print $file-&gt;vcodec         ## MPEG1
  print $file-&gt;vframes        ## 529
  print $file-&gt;vrate          ## 1000000 (bits/sec)</code></pre><h2>DESCRIPTION</h2>
<p>The Moving Picture Experts Group (MPEG) is a working group in charge of the development of standards for coded representation of digital audio and video.</p>
<p>MPEG audio and video clips are ubiquitous but using Perl to programmatically collect information about these bitstreams has to date been a kludge at best.</p>
<p>This module parses the raw bitstreams and extracts information from the packet headers. It supports Audio, Video, and System (multiplexed audio and video) packets so it can be used on nearly every MPEG you encounter.</p> <h2>METHODS</h2>
<p>Video::Info::MPEG is a derived class of Video::Info, a factory module &quot;designed to meet your multimedia needs for many types of files&quot;.</p>
<dl> 
<dt>new( -file =&gt; FILE )</dt> 
<dd>Constructor. Requires the -file argument and returns an Video::Info::MPEG object.</dd> 
<dt><b>probe()</b></dt> 
<dd>Parses the bitstreams in the FILE provided to the constructor. Returns 1 on success or 0 if the FILE could not be parsed as a valid MPEG audio, video, or system stream.</dd>
</dl> <h2>INHERITED METHODS</h2>
<p>These methods are inherited from Video::Info. While Video::Info may have changed since this documentation was written, they are provided here for convenience.</p>
<dl> 
<dt><b>type()</b></dt> 
<dd>Returns the type of file. This should always be MPEG.</dd> 
<dt><b>comments()</b></dt> 
<dd>Returns the contents of the userdata MPEG extension. This often contains information about the encoder software.</dd>
</dl> <h3>Audio Methods</h3>
<dl> 
<dt><b>astreams()</b></dt> 
<dd>Returns the number of audio bitstreams in the file. Usually 0 or 1.</dd> 
<dt><b>acodec()</b></dt> 
<dd>Returns the audio codec</dd> 
<dt><b>acodecraw()</b></dt> 
<dd>Returns the hexadecimal audio codec.</dd> 
<dt><b>achans()</b></dt> 
<dd>Returns the number of audio channels.</dd> 
<dt><b>arate()</b></dt> 
<dd>Returns the audio rate in bits per second.</dd>
</dl> <h3>Video Methods</h3>
<dl> 
<dt><b>vstreams()</b></dt> 
<dd>Returns the number of video bitstreams in the file. Usually 0 or 1.</dd> 
<dt><b>fps()</b></dt> 
<dd>Returns the floating point number of frames per second.</dd> 
<dt><b>height()</b></dt> 
<dd>Returns the number of vertical pixels (the video height).</dd> 
<dt><b>width()</b></dt> 
<dd>Returns the number of horizontal pixels (the video width).</dd> 
<dt><b>vcodec()</b></dt> 
<dd>Returns the video codec (e.g. MPEG1 or MPEG2).</dd> 
<dt><b>vframes()</b></dt> 
<dd>Returns the number of video frames.</dd> 
<dt><b>vrate()</b></dt> 
<dd>Returns the video bitrate in bits per second.</dd>
</dl> <h2>EVIL DIRECT ACCESS TO CLASS DATA</h2>
<p>So you secretly desire to be the evil Spock, eh? Well rub your goatee and read on.</p>
<p>There are some MPEG-specific attributes that don't yet fit nicely into Video::Info. I am documenting them here for the sake of completeness.</p>
<p>Note that if you use these, you may have to make changes when new versions of this package are released. There will be elegant ways to access them in the future but we wanted to get this out there.</p>
<p>These apply to audio bitstreams:</p>
<dl> 
<dt>version</dt> 
<dd>The MPEG version. e.g. 1, 2, or 2.5</dd> 
<dt>layer</dt> 
<dd>The MPEG layer. e.g. 1, 2, 3.</dd> 
<dt>mode</dt> 
<dd>The audio mode. This is one of:  <pre>  Mono
  Stereo
  Dual Channel
  Intensity stereo on bands 4-31/32
  Intensity stereo on bands 8-31/32
  Intensity stereo on bands 12-31/32
  Intensity stereo on bands 16-31/32
  Intensity stereo off, M/S stereo off
  Intensity stereo on, M/S stereo off
  Intensity stereo off, M/S stereo on
  Intensity stereo on, M/S stereo on
    </pre> </dd> 
<dt>emphasis</dt> 
<dd>The audio emphasis, if any.  <pre>  No Emphasis
  50/15us
  Unknown
  CCITT J 17
  Undefined
    </pre> </dd> 
<dt>sampling</dt> 
<dd>The sampling rate (e.g. 22050, 44100, etc.)</dd> 
<dt>protect</dt> 
<dd>The value of the protection bit. This is used to indicate copying is prohibited but is different than <b>copyright()</b>. <p>These apply to video:</p> </dd> 
<dt>aspect</dt> 
<dd>The aspect ratio if the ratio falls into one of the defined standards. Otherwise, it's Reserved.  <pre>  Forbidden
  1/1 (VGA)
  4/3 (TV)
  16/9 (Large TV)
  2.21/1 (Cinema)
  Reserved
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<p>Benjamin R. Ginter, &lt;bginter@asicommunications.com&gt; Allen Day, &lt;allenday@ucla.edu&gt;</p> <h2>COPYRIGHT</h2>
<pre> Copyright (c) 2001-2002
 Aladdin Free Public License (see LICENSE for details)
 Benjamin R. Ginter &lt;bginter@asicommunications.com&gt;, Allen Day &lt;allenday@ucla.edu&gt;
</pre> <h2>SEE ALSO</h2>
<p>Video::Info Video::Info::RIFF Video::Info::ASF</p>
