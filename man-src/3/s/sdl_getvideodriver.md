---
title: "SDL_GetVideoDriver(3)"
name: "sdl_getvideodriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getvideodriver/"
description: "SDL_GetVideoDriver – Get the name of a built in video driver."
---

<p>SDL_GetVideoDriver – Get the name of a built in video driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const char * SDL_GetVideoDriver(int index);</code></pre><h2>DESCRIPTION</h2>
<p>The video drivers are presented in the order in which they are normally checked during initialization.</p>
<p>The names of drivers are all simple, low-ASCII identifiers, like &quot;cocoa&quot;, &quot;x11&quot; or &quot;windows&quot;. These never have Unicode characters, and are not meant to be proper names.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>index</i></dt> 
<dd>the index of a video driver.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the video driver with the given <b>index</b>, or NULL if index is out of bounds.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumVideoDrivers</b>(3)</p>
