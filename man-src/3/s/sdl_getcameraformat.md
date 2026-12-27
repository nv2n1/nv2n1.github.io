---
title: "SDL_GetCameraFormat(3)"
name: "sdl_getcameraformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameraformat/"
description: "SDL_GetCameraFormat – Get the spec that a camera is using when generating images."
---

<p>SDL_GetCameraFormat – Get the spec that a camera is using when generating images.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
bool SDL_GetCameraFormat(SDL_Camera *camera, SDL_CameraSpec *spec);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this might not be the native format of the hardware, as SDL might be converting to this format behind the scenes.</p>
<p>If the system is waiting for the user to approve access to the camera, as some platforms require, this will return false, but this isn't necessarily a fatal error; you should either wait for an <b>SDL_EVENT_CAMERA_DEVICE_APPROVED</b> (or <b>SDL_EVENT_CAMERA_DEVICE_DENIED</b>) event, or poll <b>SDL_GetCameraPermissionState</b>() occasionally until it returns non-zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>opened camera device.</dd> 
<dt><i>spec</i></dt> 
<dd>the <b>SDL_CameraSpec</b> to be initialized by this function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenCamera</b>(3)</p>
