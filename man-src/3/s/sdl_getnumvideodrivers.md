---
title: "SDL_GetNumVideoDrivers(3)"
name: "sdl_getnumvideodrivers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumvideodrivers/"
description: "SDL_GetNumVideoDrivers – Get the number of video drivers compiled into SDL."
---

<p>SDL_GetNumVideoDrivers – Get the number of video drivers compiled into SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
int SDL_GetNumVideoDrivers(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the number of built in video drivers.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetVideoDriver</b>(3)</p>
