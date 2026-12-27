---
title: "SDL_ReleaseCameraFrame(3)"
name: "sdl_releasecameraframe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasecameraframe/"
description: "SDL_ReleaseCameraFrame – Release a frame of video acquired from a camera."
---

<p>SDL_ReleaseCameraFrame – Release a frame of video acquired from a camera.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_camera.h&gt;
void SDL_ReleaseCameraFrame(SDL_Camera *camera, SDL_Surface *frame);</code></pre><h2>DESCRIPTION</h2>
<p>Let the back-end re-use the internal buffer for camera.</p>
<p>This function _must_ be called only on surface objects returned by <b>SDL_AcquireCameraFrame</b>(). This function should be called as quickly as possible after acquisition, as SDL keeps a small FIFO queue of surfaces for video frames; if surfaces aren't released in a timely manner, SDL may drop upcoming video frames from the camera.</p>
<p>If the app needs to keep the surface for a significant time, they should make a copy of it and release the original.</p>
<p>The app should not use the surface again after calling this function; assume the surface is freed and the pointer is invalid.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>camera</i></dt> 
<dd>opened camera device.</dd> 
<dt><i>frame</i></dt> 
<dd>the video frame surface to release.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AcquireCameraFrame</b>(3)</p>
