---
title: "SDL_GetCameraPosition(3)"
name: "sdl_getcameraposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameraposition/"
description: "SDL_GetCameraPosition – Get the position of the camera in relation to the system."
---

<p>SDL_GetCameraPosition – Get the position of the camera in relation to the system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_CameraPosition SDL_GetCameraPosition(SDL_CameraID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>Most platforms will report UNKNOWN, but mobile devices, like phones, can often make a distinction between cameras on the front of the device (that points towards the user, for taking &quot;selfies&quot;) and cameras on the back (for filming in the direction the user is facing).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the camera device instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the position of the camera on the system hardware.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameras</b>(3)</p>
