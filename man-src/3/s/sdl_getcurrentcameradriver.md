---
title: "SDL_GetCurrentCameraDriver(3)"
name: "sdl_getcurrentcameradriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrentcameradriver/"
description: "SDL_GetCurrentCameraDriver – Get the name of the current camera driver."
---

<p>SDL_GetCurrentCameraDriver – Get the name of the current camera driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
const char * SDL_GetCurrentCameraDriver(void);</code></pre><h2>DESCRIPTION</h2>
<p>The names of drivers are all simple, low-ASCII identifiers, like &quot;v4l2&quot;, &quot;coremedia&quot; or &quot;android&quot;. These never have Unicode characters, and are not meant to be proper names.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the name of the current camera driver or NULL if no driver has been initialized.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
