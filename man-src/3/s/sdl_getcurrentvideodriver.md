---
title: "SDL_GetCurrentVideoDriver(3)"
name: "sdl_getcurrentvideodriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrentvideodriver/"
description: "SDL_GetCurrentVideoDriver – Get the name of the currently initialized video driver."
---

<p>SDL_GetCurrentVideoDriver – Get the name of the currently initialized video driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const char * SDL_GetCurrentVideoDriver(void);</code></pre><h2>DESCRIPTION</h2>
<p>The names of drivers are all simple, low-ASCII identifiers, like &quot;cocoa&quot;, &quot;x11&quot; or &quot;windows&quot;. These never have Unicode characters, and are not meant to be proper names.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the name of the current video driver or NULL if no driver has been initialized.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumVideoDrivers</b>(3), <b>SDL_GetVideoDriver</b>(3)</p>
