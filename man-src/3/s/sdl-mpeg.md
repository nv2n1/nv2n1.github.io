---
title: "SDL::MPEG(3)"
name: "sdl-mpeg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mpeg/"
description: "SDL::MPEG – a SDL perl extension"
---

<p>SDL::MPEG – a SDL perl extension</p> <h2>CATEGORY</h2>
<p>TODO</p> <h2>SYNOPSIS</h2>
<pre><code>  $info = SDL::MPEG-&gt;new( -from =&gt; $mpeg );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SDL::MPEG&quot; provides an interface to querying the status of a SMPEG stream.</p> <h3>METHODS</h3>
<ul> <li>&quot;SDL::MPEG::has_audio&quot; returns true if it has audio track</li> <li>&quot;SDL::MPEG::has_video&quot; returns true if it has a video track</li> <li>&quot;SDL::MPEG::width&quot; returns the width of the video in pixels</li> <li>&quot;SDL::MPEG::height&quot; returns the height of the video in pixels</li> <li>&quot;SDL::MPEG::size&quot; returns the total size of the clip in bytes</li> <li>&quot;SDL::MPEG::offset&quot; returns the offset into the clip in bytes</li> <li>&quot;SDL::MPEG::frame&quot; returns the offset into the clip in frames</li> <li>&quot;SDL::MPEG::fps&quot; returns the play rate in frames per second</li> <li>&quot;SDL::MPEG::time&quot; returns the current play time in seconds</li> <li>&quot;SDL::MPEG::length&quot; returns the total play time in seconds</li>
</ul> <h2>AUTHOR</h2>
<p>David J. Goehrig</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b>SDL::Video</b>(3)</p>
