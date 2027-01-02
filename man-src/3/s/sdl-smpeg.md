---
title: "SDL::SMPEG(3)"
name: "sdl-smpeg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-smpeg/"
description: "SDL::SMPEG – a SDL perl extension"
---

<p>SDL::SMPEG – a SDL perl extension</p> <h2>CATEGORY</h2>
<p>TODO</p> <h2>SYNOPSIS</h2>
<pre><code>  $video = SDL::SMPEG-&gt;new( -name =&gt; 'pr0n.mpg' );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SDL::SMPEG&quot; adds support for MPEG video to your SDL Perl application. SMPEGs are objects bound to surfaces, whose playback is controlled through the object's interface.</p> <h3>METHODS</h3>
<ul> <li>SDL::SMPEG::error() returns any error messages associated with playback</li> <li>SDL::SMPEG::audio(bool) enables or disables audio playback, (on by default)</li> <li>SDL::SMPEG::video(bool) enables or disable video playback, (on by default)</li> <li>SDL::SMPEG::loop(bool) enables or disable playback looping (off by default)</li> <li>SDL::SMPEG::volume(int) set the volume as per the mixer volume</li> <li>SDL::SMPEG:display(surface) binds the clip to a display surface</li> <li>&quot;SDL::SMPEG::scale([x,y]|[surface]|int)&quot; scales the clip by either x,y factors, scales to the image dimensions, or a single scalar.</li> <li>SDL::SMPEG::play() plays the video clip, call SDL::SMPEG::display() before playing</li> <li>SDL::SMPEG::pause() pauses video playback</li> <li>SDL::SMPEG::stop() stops video playback</li> <li>SDL::SMPEG::rewind() resets the clip to the beginning</li> <li>SDL::SMPEG::seek(offset) seeks to a particular byte offset</li> <li>SDL::SMPEG::skip(time) skips to a particular time</li> <li>SDL::SMPEG::region(rect) takes a SDL::Rect and defines the display area</li> <li>SDL::SMPEG::frame(int) renders a specific frame to the screen</li> <li>SDL::SMPEG::info() returns a new &quot;SDL::MPEG&quot; object reflecting the current status</li> <li>SDL::SMPEG::status() returns either SMPEG_PLAYING or SMPEG_STOPPED or SMPEG_ERROR</li>
</ul> <h2>AUTHOR</h2>
<p>David J. Goehrig</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b>SDL::Surface</b>(3) <b>SDL::MPEG</b>(3)</p>
