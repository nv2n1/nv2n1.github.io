---
title: "SDL_GetCameraSupportedFormats(3)"
name: "sdl_getcamerasupportedformats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcamerasupportedformats/"
description: "SDL_GetCameraSupportedFormats – Get the list of native formats/sizes a camera supports."
---

<p>SDL_GetCameraSupportedFormats – Get the list of native formats/sizes a camera supports.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_CameraSpec ** SDL_GetCameraSupportedFormats(SDL_CameraID instance_id, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>This returns a list of all formats and frame sizes that a specific camera can offer. This is useful if your app can accept a variety of image formats and sizes and so want to find the optimal spec that doesn't require conversion.</p>
<p>This function isn't strictly required; if you call <b>SDL_OpenCamera</b> with a NULL spec, SDL will choose a native format for you, and if you instead specify a desired format, it will transparently convert to the requested format on your behalf.</p>
<p>If <b>count</b> is not NULL, it will be filled with the number of elements in the returned array.</p>
<p>Note that it's legal for a camera to supply an empty list. This is what will happen on Emscripten builds, since that platform won't tell _anything_ about available cameras until you've opened one, and won't even tell if there _is_ a camera until the user has given you permission to check through a scary warning popup.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the camera device instance ID.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of elements in the list, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of pointers to <b>SDL_CameraSpec</b> or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCameras</b>(3), <b>SDL_OpenCamera</b>(3)</p>
