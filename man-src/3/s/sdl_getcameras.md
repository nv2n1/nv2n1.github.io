---
title: "SDL_GetCameras(3)"
name: "sdl_getcameras"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameras/"
description: "SDL_GetCameras – Get a list of currently connected camera devices."
---

<p>SDL_GetCameras – Get a list of currently connected camera devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_CameraID * SDL_GetCameras(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of cameras returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of camera instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenCamera</b>(3)</p>
