---
title: "SDL_GetCameraID(3)"
name: "sdl_getcameraid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameraid/"
description: "SDL_GetCameraID – Get the instance ID of an opened camera."
---

<p>SDL_GetCameraID – Get the instance ID of an opened camera.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_CameraID SDL_GetCameraID(SDL_Camera *camera);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>an <b>SDL_Camera</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the specified camera on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenCamera</b>(3)</p>
