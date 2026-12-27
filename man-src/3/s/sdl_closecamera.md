---
title: "SDL_CloseCamera(3)"
name: "sdl_closecamera"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closecamera/"
description: "SDL_CloseCamera – Use this function to shut down camera processing and close the camera device."
---

<p>SDL_CloseCamera – Use this function to shut down camera processing and close the camera device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
void SDL_CloseCamera(SDL_Camera *camera);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>opened camera device.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, but no thread may reference <b>device</b> once this function is called.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenCamera</b>(3)</p>
