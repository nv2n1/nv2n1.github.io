---
title: "SDL_GetCameraName(3)"
name: "sdl_getcameraname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameraname/"
description: "SDL_GetCameraName – Get the human-readable device name for a camera."
---

<p>SDL_GetCameraName – Get the human-readable device name for a camera.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
const char * SDL_GetCameraName(SDL_CameraID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the camera device instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a human-readable device name or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameras</b>(3)</p>
