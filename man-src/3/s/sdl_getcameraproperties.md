---
title: "SDL_GetCameraProperties(3)"
name: "sdl_getcameraproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcameraproperties/"
description: "SDL_GetCameraProperties – Get the properties associated with an opened camera."
---

<p>SDL_GetCameraProperties – Get the properties associated with an opened camera.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
SDL_PropertiesID SDL_GetCameraProperties(SDL_Camera *camera);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>the <b>SDL_Camera</b> obtained from <b>SDL_OpenCamera</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
